#!/usr/bin/env python3
"""
Read-only stratified corpus sampler for voice-to-style.
Zero external dependencies (Python 3 stdlib only). Never writes or modifies source files.

Supported sources:
  - antigravity : ~/.gemini/antigravity/brain/*/.system_generated/logs/transcript.jsonl
  - claude      : ~/.claude/projects/**/*.jsonl
  - codex       : ~/.codex/sessions/**/*.jsonl
  - chatgpt     : ChatGPT export conversations.json
  - text        : Any .txt/.md file or directory of notes/transcripts
"""

import argparse
import glob
import json
import os
import re
import sys
from datetime import datetime, timedelta

USER_ROLES = {"user", "human", "user_input"}
BOT_PREFIX_RE = re.compile(
    r"^\s*\[(Discord|Telegram|Slack|Bot|System|Cron|Webhook)[^\]]*\]",
    re.IGNORECASE,
)
URL_RE = re.compile(r"https?://\S+", re.IGNORECASE)
URL_SECRET_PARAM_RE = re.compile(
    r"([?&](?:api[_-]?key|token|access[_-]?token|secret|key|auth)=)[^&#\s]+",
    re.IGNORECASE,
)
DATE_RE = re.compile(r"\b(?:19|20)\d{2}[-/.](?:0?[1-9]|1[0-2])[-/.](?:0?[1-9]|[12]\d|3[01])\b")

SECRET_PATTERNS = [
    (
        re.compile(
            r"\b(sk-(?:ant-|proj-)?[A-Za-z0-9_-]{12,}|gh[po]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AIza[0-9A-Za-z_-]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16})\b"
        ),
        "[REDACTED_KEY]",
    ),
    (re.compile(r"(Bearer\s+)[A-Za-z0-9._-]{16,}", re.IGNORECASE), r"\1[REDACTED_TOKEN]"),
    (re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"), "[REDACTED_EMAIL]"),
    # International phone numbers with country code, e.g. +86 138-0013-8000 / +64 21 123 4567
    (re.compile(r"(?<!\w)\+\d{1,3}[-.\s]?(?:\d{2,4}[-.\s]?){2,3}\d{3,4}\b"), "[REDACTED_PHONE]"),
    # Mainland China 11-digit mobile numbers (13x-19x)
    (re.compile(r"(?<!\d)1[3-9]\d[-.\s]?\d{4}[-.\s]?\d{4}(?!\d)"), "[REDACTED_PHONE]"),
    # Generic 10-digit hyphen/dot-separated phone numbers (e.g. 415-555-0199), excluding YYYY-MM-DD dates
    (re.compile(r"(?<!\d)\d{3}[-.\s]\d{3}[-.\s]\d{4}(?!\d)"), "[REDACTED_PHONE]"),
    # Long numeric IDs / bank cards / national IDs (13-19 digits or 17 digits + X)
    (re.compile(r"(?<!\d)(?:\d{17}[\dXx]|\d{13,19})(?!\d)"), "[REDACTED_ID]"),
]


def redact_obvious_pii(text: str) -> str:
    """Redact obvious API keys, emails, phone numbers and long IDs without mangling URLs or dates."""
    url_tokens: list[str] = []

    def _stash_url(match: re.Match) -> str:
        cleaned = URL_SECRET_PARAM_RE.sub(r"\1[REDACTED]", match.group(0))
        idx = len(url_tokens)
        url_tokens.append(cleaned)
        return f"__VTS_URL_{idx}__"

    date_tokens: list[str] = []

    def _stash_date(match: re.Match) -> str:
        idx = len(date_tokens)
        date_tokens.append(match.group(0))
        return f"__VTS_DATE_{idx}__"

    protected = URL_RE.sub(_stash_url, text)
    protected = DATE_RE.sub(_stash_date, protected)

    for pattern, repl in SECRET_PATTERNS:
        protected = pattern.sub(repl, protected)

    for idx, val in enumerate(date_tokens):
        protected = protected.replace(f"__VTS_DATE_{idx}__", val)
    for idx, val in enumerate(url_tokens):
        protected = protected.replace(f"__VTS_URL_{idx}__", val)
    return protected


def is_noise(text: str) -> tuple[bool, str]:
    t = text.strip()
    if not t or t.startswith("<SYSTEM_MESSAGE") or "[Message] timestamp=" in t:
        return True, "system"
    if BOT_PREFIX_RE.match(t):
        return True, "bot_bridge"
    if "```" in t or len(t) > 1000 or t.count("\n") > 12:
        return True, "pasted_or_code"
    urls = URL_RE.findall(t)
    url_len = sum(len(u) for u in urls)
    non_url = URL_RE.sub("", t).strip()
    if urls and url_len > len(t) * 0.5 and len(non_url) < 15:
        return True, "url_dump"
    # Detect pasted prompt blocks / quoted lists (even when preceded by a URL)
    if (
        non_url.startswith(("「", "“", '"'))
        and ("1." in non_url and "2." in non_url)
    ):
        return True, "pasted_or_code"
    if (
        non_url.startswith(("「", "“", '"'))
        and non_url.endswith(("」", "”", '"', "）", ")"))
        and ("（" in non_url or "(" in non_url)
        and len(non_url) > 60
    ):
        return True, "pasted_or_code"
    if len(non_url) < 12:
        return True, "short_cmd"
    return False, ""


def extract_user_request(text: str) -> str:
    m = re.search(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", text, re.S)
    return m.group(1).strip() if m else text.strip()


def parse_iso_ts(val, fallback: float) -> float:
    if isinstance(val, (int, float)) and val > 0:
        return float(val)
    if isinstance(val, str) and val.strip():
        s = val.strip().replace("Z", "+00:00")
        try:
            return datetime.fromisoformat(s).timestamp()
        except ValueError:
            return fallback
    return fallback


def extract_text_blocks(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict):
                item_type = str(item.get("type", "")).lower()
                if item_type in {"tool_result", "tool_use", "image", "thinking"}:
                    continue
                txt = item.get("text") or item.get("input_text") or ""
                if isinstance(txt, str) and txt.strip():
                    parts.append(txt)
        return " ".join(parts).strip()
    return ""


def load_antigravity(base_path: str, since_ts: float):
    patterns = [
        os.path.join(base_path, "*", ".system_generated", "logs", "transcript.jsonl"),
        os.path.join(base_path, "*", "transcript.jsonl"),
    ]
    files = []
    for pat in patterns:
        files.extend(glob.glob(pat))
    files = sorted(
        {f for f in files if os.path.getmtime(f) >= since_ts},
        key=os.path.getmtime,
        reverse=True,
    )
    records = []
    for path in files:
        mtime = os.path.getmtime(path)
        ts_str = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M")
        parts = os.path.normpath(path).split(os.sep)
        conv_id = parts[-4][:6] if len(parts) >= 4 else "conv"
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        obj = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    role = obj.get("role") or obj.get("type") or ""
                    text = ""
                    if isinstance(obj.get("content"), (str, list)):
                        text = extract_text_blocks(obj["content"])
                    elif isinstance(obj.get("text"), str):
                        text = obj["text"]
                    elif isinstance(obj.get("message"), dict):
                        role = obj["message"].get("role", role)
                        text = extract_text_blocks(obj["message"].get("content", ""))
                    if str(role).lower() not in USER_ROLES:
                        continue
                    records.append((mtime, ts_str, conv_id, extract_user_request(text)))
        except OSError:
            continue
    return len(files), records


def load_claude(base_path: str, since_ts: float):
    files = glob.glob(os.path.join(base_path, "**", "*.jsonl"), recursive=True)
    files = sorted(
        {f for f in files if os.path.getmtime(f) >= since_ts},
        key=os.path.getmtime,
        reverse=True,
    )
    records = []
    for path in files:
        mtime = os.path.getmtime(path)
        conv_id = os.path.splitext(os.path.basename(path))[0][:6]
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        obj = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    if obj.get("isMeta") or obj.get("isSidechain"):
                        continue
                    msg = obj.get("message") if isinstance(obj.get("message"), dict) else {}
                    role = msg.get("role") or obj.get("type") or obj.get("role") or ""
                    if str(role).lower() not in USER_ROLES:
                        continue
                    rec_ts = parse_iso_ts(obj.get("timestamp"), mtime)
                    if rec_ts < since_ts:
                        continue
                    text = extract_text_blocks(msg.get("content") if msg else obj.get("content", ""))
                    if not text:
                        continue
                    ts_str = datetime.fromtimestamp(rec_ts).strftime("%Y-%m-%d %H:%M")
                    records.append((rec_ts, ts_str, conv_id, text.strip()))
        except OSError:
            continue
    return len(files), records


def load_codex(base_path: str, since_ts: float):
    files = glob.glob(os.path.join(base_path, "**", "*.jsonl"), recursive=True)
    files = sorted(
        {f for f in files if os.path.getmtime(f) >= since_ts},
        key=os.path.getmtime,
        reverse=True,
    )
    records = []
    for path in files:
        mtime = os.path.getmtime(path)
        conv_id = os.path.splitext(os.path.basename(path))[0][-6:]
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        obj = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    rec_ts = parse_iso_ts(obj.get("timestamp"), mtime)
                    if rec_ts < since_ts:
                        continue
                    text = ""
                    payload = obj.get("payload") if isinstance(obj.get("payload"), dict) else {}
                    obj_type = str(obj.get("type", "")).lower()
                    if obj_type == "event_msg" and str(payload.get("type", "")).lower() == "user_message":
                        text = str(payload.get("message") or payload.get("text") or "").strip()
                    elif obj_type == "response_item" and str(payload.get("role", "")).lower() in USER_ROLES:
                        text = extract_text_blocks(payload.get("content", ""))
                    elif str(obj.get("role", "")).lower() in USER_ROLES:
                        text = extract_text_blocks(obj.get("content", ""))
                    if not text:
                        continue
                    ts_str = datetime.fromtimestamp(rec_ts).strftime("%Y-%m-%d %H:%M")
                    records.append((rec_ts, ts_str, conv_id, text.strip()))
        except OSError:
            continue
    return len(files), records


def load_chatgpt(file_path: str, since_ts: float):
    records = []
    conv_count = 0
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        data = json.load(f)
    if not isinstance(data, list):
        return 0, records
    for conv in data:
        if not isinstance(conv, dict):
            continue
        c_time = conv.get("update_time") or conv.get("create_time") or 0
        if c_time and float(c_time) < since_ts:
            continue
        conv_count += 1
        cid = str(conv.get("id", "gpt"))[:6]
        mapping = conv.get("mapping") or {}
        for node in mapping.values():
            msg = (node or {}).get("message") or {}
            author = (msg.get("author") or {}).get("role", "")
            if str(author).lower() not in USER_ROLES:
                continue
            m_time = msg.get("create_time") or c_time or 0
            if m_time and float(m_time) < since_ts:
                continue
            parts = (msg.get("content") or {}).get("parts") or []
            text = " ".join(p for p in parts if isinstance(p, str)).strip()
            ts_str = (
                datetime.fromtimestamp(float(m_time)).strftime("%Y-%m-%d %H:%M")
                if m_time
                else "unknown"
            )
            records.append((float(m_time or 0), ts_str, cid, text))
    return conv_count, records


def load_text(target_path: str, since_ts: float):
    files = []
    if os.path.isdir(target_path):
        for ext in ("*.txt", "*.md"):
            files.extend(glob.glob(os.path.join(target_path, "**", ext), recursive=True))
    elif os.path.isfile(target_path):
        files = [target_path]
    files = [f for f in files if os.path.getmtime(f) >= since_ts]
    records = []
    for path in files:
        mtime = os.path.getmtime(path)
        ts_str = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M")
        tag = os.path.basename(path)[:12]
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                raw = f.read()
        except OSError:
            continue
        for para in re.split(r"\n\s*\n+", raw):
            para = para.strip()
            if para:
                records.append((mtime, ts_str, tag, para))
    return len(files), records


def pick_even(items, quota):
    if quota <= 0 or not items:
        return []
    if len(items) <= quota:
        return list(items)
    step = len(items) / quota
    return [items[int(i * step)] for i in range(quota)]


def stratified_sample(valid, max_samples: int):
    if len(valid) <= max_samples:
        return valid
    short = [x for x in valid if len(x[3]) <= 60]
    med = [x for x in valid if 60 < len(x[3]) <= 300]
    lng = [x for x in valid if len(x[3]) > 300]
    q_short = max(1, int(max_samples * 0.30))
    q_med = max(1, int(max_samples * 0.50))
    q_long = max(1, max_samples - q_short - q_med)
    chosen = pick_even(short, q_short) + pick_even(med, q_med) + pick_even(lng, q_long)
    if len(chosen) < max_samples:
        chosen_ids = {id(x) for x in chosen}
        rem = [x for x in valid if id(x) not in chosen_ids]
        chosen.extend(pick_even(rem, max_samples - len(chosen)))
    chosen.sort(key=lambda x: x[0], reverse=True)
    return chosen[:max_samples]


def default_source_path(source: str) -> str:
    home = os.path.expanduser("~")
    if source == "antigravity":
        return os.path.join(home, ".gemini", "antigravity", "brain")
    if source == "claude":
        return os.path.join(home, ".claude", "projects")
    if source == "codex":
        return os.path.join(home, ".codex", "sessions")
    return ""


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="Read-only corpus sampler for voice-to-style")
    parser.add_argument(
        "--source",
        choices=["antigravity", "claude", "codex", "chatgpt", "text"],
        default="antigravity",
    )
    parser.add_argument("--path", default="", help="Override source file or directory path")
    parser.add_argument("--since", default="", help="Start date YYYY-MM-DD (inclusive, local time)")
    parser.add_argument("--days", type=int, default=7, help="Fallback lookback days if --since omitted")
    parser.add_argument("--max-samples", type=int, default=50, help="Max stratified samples to output")
    parser.add_argument("--max-chars", type=int, default=320, help="Max chars per printed sample")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args()

    if args.since:
        since_dt = datetime.strptime(args.since, "%Y-%m-%d")
    else:
        since_dt = datetime.now() - timedelta(days=args.days)
    since_ts = since_dt.timestamp()

    target_path = args.path or default_source_path(args.source)
    if not target_path or not os.path.exists(target_path):
        print(f"ERROR: Source path not found: {target_path}", file=sys.stderr)
        sys.exit(1)

    loaders = {
        "antigravity": load_antigravity,
        "claude": load_claude,
        "codex": load_codex,
        "chatgpt": load_chatgpt,
        "text": load_text,
    }
    file_count, records = loaders[args.source](target_path, since_ts)

    noise_counts = {"system": 0, "bot_bridge": 0, "pasted_or_code": 0, "url_dump": 0, "short_cmd": 0}
    valid = []
    seen = set()
    for rec in records:
        bad, reason = is_noise(rec[3])
        if bad:
            noise_counts[reason] = noise_counts.get(reason, 0) + 1
            continue
        norm = re.sub(r"\s+", " ", rec[3]).strip()
        if norm in seen:
            continue
        seen.add(norm)
        valid.append((rec[0], rec[1], rec[2], redact_obvious_pii(norm)))

    valid.sort(key=lambda x: x[0], reverse=True)
    short_n = sum(1 for x in valid if len(x[3]) <= 60)
    med_n = sum(1 for x in valid if 60 < len(x[3]) <= 300)
    long_n = sum(1 for x in valid if len(x[3]) > 300)
    total_chars = sum(len(x[3]) for x in valid)
    sampled = stratified_sample(valid, args.max_samples)

    if args.json:
        payload = {
            "source": args.source,
            "since": since_dt.strftime("%Y-%m-%d"),
            "files_scanned": file_count,
            "raw_user_turns": len(records),
            "valid_utterances": len(valid),
            "valid_chars": total_chars,
            "buckets": {"short": short_n, "medium": med_n, "long": long_n},
            "filtered_noise": noise_counts,
            "samples": [
                {
                    "timestamp": ts_str,
                    "source_id": cid,
                    "chars": len(text),
                    "text": text[: args.max_chars] + ("..." if len(text) > args.max_chars else ""),
                }
                for _, ts_str, cid, text in sampled
            ],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    print("=== VOICE-TO-STYLE SAMPLING SUMMARY ===")
    print(f"source: {args.source} | since: {since_dt.strftime('%Y-%m-%d')} | files_scanned: {file_count}")
    print(f"raw_user_turns: {len(records)} | valid_utterances: {len(valid)} | valid_chars: {total_chars}")
    if valid:
        print(
            f"buckets: short(12-60)={short_n} ({short_n*100//len(valid)}%) | "
            f"medium(61-300)={med_n} ({med_n*100//len(valid)}%) | "
            f"long(300+)={long_n} ({long_n*100//len(valid)}%)"
        )
    print(f"filtered_noise: {json.dumps(noise_counts, ensure_ascii=False)}")
    print(f"sampled_output: {len(sampled)} / {len(valid)}")
    print("=== STRATIFIED SAMPLES (USER ONLY, PRE-REDACTED) ===")
    for _, ts_str, cid, text in sampled:
        snippet = text[: args.max_chars] + ("..." if len(text) > args.max_chars else "")
        print(f"- [{ts_str} | {cid} | {len(text)}c] {snippet}")


if __name__ == "__main__":
    main()
