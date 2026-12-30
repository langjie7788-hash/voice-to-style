# Voice-to-Style

> **Every voice memo and daily AI chat you write can quietly evolve into an Agent that sounds genuinely like you.**  
> [中文文档](./README.md) | English

`voice-to-style` is a zero-dependency, MIT-licensed Agent Skill that combines **anti-AI-slop polishing** with **personal voice extraction and weekly incremental evolution**. It works natively with **Antigravity, Claude Code, Codex, and Cursor** (any tool supporting standard `SKILL.md`).

---

## Why `voice-to-style`?

Most "humanize AI writing" skills stop at deleting clichés like *"in conclusion"* or *"leverage synergy"*. That removes generic AI slop, yet the result still sounds like a generic stranger—or worse, overcorrects into forced slang.

Meanwhile, you already produce thousands of authentic words every week via voice-to-text and daily AI chats. `voice-to-style` turns those real utterances into a **portable, standalone personal writing Skill (`SKILL.md`)** while solving three hard problems:

1. **No empty questionnaires**: Real transcripts capture your rhythm, skepticism, and vocabulary far better than abstract adjectives like *"natural and clear"*.
2. **ASR cleanup + zero-leak privacy**: Automatically separates speech-to-text misrecognitions and filler words from genuine vocal markers, and blocks 7 categories of PII/secrets before anything is written.
3. **Anti-overcorrection + anti-bloat**: Enforces guardrails on both ends (neither robotic corporate speak nor forced slang) and caps core rules at ~10 so weekly updates never bloat your prompt context.

---

## Same Prompt, Three Outputs (Blind Comparison)

**Raw voice memo**: *"I tried this tool for a week. Most of its 100+ features are overkill for normal people, so I only kept two lightweight checks."*

| Approach | Output |
| :--- | :--- |
| **Raw LLM** | *"In conclusion, this comprehensive solution empowers users by streamlining workflows and unlocking productivity across diverse scenarios."* (Classic AI slop) |
| **Generic Anti-AI-Slop** | *"Bro this thing is INSANE, totally crushes everything else—just nuke the fancy stuff and run with it!"* (Overcorrected / forced persona) |
| **`voice-to-style` Personal Skill** | *"It ships with over a hundred tools, most of which normal users never touch. After a week of trying it, I only kept two lightweight checks—turns out that's plenty."* (Grounded, balanced, sounds like you) |

---

## Real-World Benchmark (Local Sampler)

Running the built-in zero-dependency read-only script (`scripts/sample_corpus.py`) on 7 days of real local Antigravity logs:

- **Scanned**: `94` conversation files (`396` raw user turns) in `< 1s`
- **Filtered noise**: `198` turns automatically dropped (`50.0%` noise reduction — `122` short commands, `53` system wrappers, `17` pasted blocks/code, `4` bare URL dumps, `2` bot bridges)
- **Clean output**: `198` high-signal utterances (`15,446` chars), stratified into `50` balanced short/medium/long samples — cutting LLM context token usage by **95%+** compared to reading raw logs.

---

## Quick Install

Copy the `voice-to-style/` folder into your Agent's skills directory:

- **Antigravity**: `~/.gemini/config/skills/voice-to-style/`
- **Claude Code**: `~/.claude/skills/voice-to-style/` (or `.claude/skills/voice-to-style/`)
- **Codex / Generic Agents**: `~/.agents/skills/voice-to-style/`
- **Cursor**: `.cursor/skills/voice-to-style/`

---

## Built-in Read-Only Sampler (`scripts/sample_corpus.py`)

Python 3 stdlib only. Never modifies source files. Supports `antigravity`, `claude`, `codex`, `chatgpt`, and `text`:

```bash
# Antigravity (~/.gemini/antigravity/brain)
python scripts/sample_corpus.py --source antigravity --days 7 --max-samples 50

# Claude Code (~/.claude/projects)
python scripts/sample_corpus.py --source claude --days 14 --max-samples 50

# Codex (~/.codex/sessions)
python scripts/sample_corpus.py --source codex --days 14 --max-samples 50

# ChatGPT export (conversations.json)
python scripts/sample_corpus.py --source chatgpt --path /path/to/conversations.json --days 30

# Local voice transcripts / Markdown notes
python scripts/sample_corpus.py --source text --path /path/to/notes --days 14
```

Run unit tests:

```bash
python -m unittest discover -s tests -v
```

---

## 4 Standard Modes

1. **Mode 1 — Extract from Scratch**: Stratified sampling (or a 3-minute 5-question voice warm-up if you have no logs) → ASR & PII cleanup → **Sampling Health Card** confirmation gate → standalone 7-section `<slug>-writing-style/SKILL.md` (see [`examples/sample-output-skill.md`](examples/sample-output-skill.md)).
2. **Mode 2 — Incremental Refinement**: Feed new voice notes or `AI draft → your manual edit` pairs to refine rules without bloat.
3. **Mode 3 — Privacy & Blind-Test Audit**: Audit any existing writing Skill for accidental PII, ASR typos, or overcorrection before sharing.
4. **Mode 4 — Weekly Effortless Review**: Reads the dedicated `[voice-to-style sync: YYYY-MM-DD]` watermark, stays silent if `< 20` valid utterances or zero new delta, and proposes at most 1–3 concise updates (requiring merge/pruning first if > 10 rules). Never overwrites silently.

---

## Author & Companion Skill

- **Author**: Will (X / Twitter: [@WillDiary95](https://x.com/WillDiary95))
- **Companion Skill**: [`samepage`](https://github.com/langjie7788-hash/samepage) — Keep any coding/desktop Agent on the same page across new chats using 3 plain Markdown files.

## License

[MIT](./LICENSE) © 2026 Will (@WillDiary95)
