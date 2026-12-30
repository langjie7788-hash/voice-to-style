#!/usr/bin/env python3
"""Zero-dependency unit tests for scripts/sample_corpus.py."""

import json
import os
import sys
import tempfile
import unittest
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import sample_corpus as sc


class TestSampleCorpus(unittest.TestCase):
    def test_redact_preserves_dates_and_urls(self):
        text = "2026-12-30 看完 https://x.com/example/status/1987654321098765432 觉得不错"
        out = sc.redact_obvious_pii(text)
        self.assertIn("2026-12-30", out)
        self.assertIn("1987654321098765432", out)
        self.assertNotIn("[REDACTED", out)

    def test_redact_catches_secrets_emails_phones_ids(self):
        text = (
            "key=sk-ant-1234567890abcdef "
            "email=alice@example.com "
            "phone=+86 138-0013-8000 "
            "mobile=13912345678 "
            "card=6222021234567890123 "
            "url=https://api.example.com/v1?api_key=secret123456&ok=1"
        )
        out = sc.redact_obvious_pii(text)
        self.assertIn("[REDACTED_KEY]", out)
        self.assertIn("[REDACTED_EMAIL]", out)
        self.assertIn("[REDACTED_PHONE]", out)
        self.assertIn("[REDACTED_ID]", out)
        self.assertIn("api_key=[REDACTED]&ok=1", out)
        self.assertNotIn("secret123456", out)
        self.assertNotIn("13912345678", out)

    def test_noise_filter_catches_pasted_prompt_after_url(self):
        pasted = "https://x.com/demo/status/1234567890 「帮我做诊断：1. 找出问题；2. 给我重写清单」"
        bad, reason = sc.is_noise(pasted)
        self.assertTrue(bad)
        self.assertEqual(reason, "pasted_or_code")

        real_voice = "说白了，这工具平时拿来给自己的对话做个体检挺省心的，不用折腾复杂配置。"
        bad2, _ = sc.is_noise(real_voice)
        self.assertFalse(bad2)

    def test_load_claude_and_codex_jsonl(self):
        now_iso = datetime.now().isoformat()
        with tempfile.TemporaryDirectory() as tmp:
            claude_dir = os.path.join(tmp, "proj-a")
            os.makedirs(claude_dir)
            claude_file = os.path.join(claude_dir, "sess01.jsonl")
            with open(claude_file, "w", encoding="utf-8") as f:
                f.write(json.dumps({"type": "user", "timestamp": now_iso, "message": {"role": "user", "content": "我觉得这个界面太复杂了，把多余按钮都去掉。"}}) + "\n")
                f.write(json.dumps({"type": "user", "isMeta": True, "timestamp": now_iso, "message": {"role": "user", "content": "meta message should skip"}}) + "\n")
                f.write(json.dumps({"type": "assistant", "timestamp": now_iso, "message": {"role": "assistant", "content": "好的，我来修改。"}}) + "\n")

            n_files, claude_recs = sc.load_claude(tmp, 0)
            self.assertEqual(n_files, 1)
            self.assertEqual(len(claude_recs), 1)
            self.assertIn("把多余按钮都去掉", claude_recs[0][3])

            codex_file = os.path.join(tmp, "rollout-01.jsonl")
            with open(codex_file, "w", encoding="utf-8") as f:
                f.write(json.dumps({"type": "event_msg", "timestamp": now_iso, "payload": {"type": "user_message", "message": "别写那么长，直接给三条最实在的建议就行。"}}) + "\n")
                f.write(json.dumps({"type": "response_item", "timestamp": now_iso, "payload": {"role": "assistant", "content": [{"type": "text", "text": "收到"}]}}) + "\n")

            _, codex_recs = sc.load_codex(tmp, 0)
            self.assertEqual(len(codex_recs), 1)
            self.assertIn("直接给三条最实在的建议", codex_recs[0][3])


if __name__ == "__main__":
    unittest.main()
