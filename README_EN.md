# Voice-to-Style

> **Every voice memo and daily AI chat you write can quietly evolve into an Agent that sounds genuinely like you.**  
> [中文文档](./README.md) | English
>
> A zero-dependency, MIT-licensed Agent Skill that combines **anti-AI-slop polishing**, **personal voice extraction**, and **weekly effortless evolution**. Works natively with **Antigravity, Claude Code, Codex, and Cursor**, plus a **zero-terminal copy-paste workflow for web ChatGPT, Claude, and Gemini**.

---

## Same Prompt, Three Outputs (Blind Comparison)

**Raw voice memo**: *"I tried this tool for a week. Most of its 100+ features are overkill for normal people, so I only kept two lightweight checks."*

| Approach | Output | Feel |
| :--- | :--- | :--- |
| **Raw LLM** | *"In conclusion, this comprehensive solution empowers users by streamlining workflows and unlocking productivity across diverse scenarios."* | Classic AI slop & corporate clichés |
| **Generic Anti-AI-Slop** | *"Bro this thing is INSANE, totally crushes everything else—just nuke the fancy stuff and run with it!"* | Overcorrected, forced persona |
| **`voice-to-style` Personal Skill** | *"It ships with over a hundred tools, most of which normal users never touch. After a week of trying it, I only kept two lightweight checks—turns out that's plenty."* | Grounded, balanced, genuinely sounds like you |

> No AI model understands your exact voice out of the box. Instead of chasing a new model every two weeks, turn the words you already speak and type every day into a portable style guide that gets sharper over time.

---

## How It Works

```mermaid
flowchart LR
    Sources["Sources: Local Agent Logs / ChatGPT Export / Voice Notes / 5-Question Warm-up"] --> Sampler["Step 1: sample_corpus.py Read-Only Sampling (95%+ Fewer Tokens)"]
    Sampler --> Clean["Step 2: ASR Typo Cleanup + 7-Category PII Redaction"]
    Clean --> Extract["Step 3: 6-Dimension Personal Voice Fingerprint"]
    Extract --> Gate["Step 4: Sampling Health Card (Human Approval Gate)"]
    Gate --> Output["Step 5: Standalone 7-Section SKILL.md (Anti-Bloat Cap)"]
    Output --> Evolve["Mode 2 / Mode 4: Edit Pairs & Weekly 1-3 Proposals"]
    Evolve --> Gate
```

---

## 10-Second Quickstart

### Option A | Desktop AI Agents (Antigravity / Claude Code / Codex / Cursor)

#### 1. Fastest: Let Your Agent Install It
Send this repository URL to Antigravity, Claude Code, Codex, or Cursor and say:

```text
Install https://github.com/langjie7788-hash/voice-to-style as a global skill named voice-to-style (keeping scripts/, references/, and examples/).
```

#### 2. Manual Install
Copy the `voice-to-style/` folder into your Agent's skills directory:
- **Antigravity (AGY)**: `~/.gemini/config/skills/voice-to-style/`
- **Claude Code**: `~/.claude/skills/voice-to-style/` (or `.claude/skills/voice-to-style/` per project)
- **Codex / Generic Agents**: `~/.agents/skills/voice-to-style/`
- **Cursor**: `.cursor/skills/voice-to-style/`

#### 3. Built-in Read-Only Sampler (`scripts/sample_corpus.py`, Python 3 Stdlib Only)
```bash
# Antigravity (~/.gemini/antigravity/brain)
python scripts/sample_corpus.py --source antigravity --days 7 --max-samples 50

# Claude Code (~/.claude/projects)
python scripts/sample_corpus.py --source claude --days 14 --max-samples 50

# Codex (~/.codex/sessions)
python scripts/sample_corpus.py --source codex --days 14 --max-samples 50

# ChatGPT export (conversations.json)
python scripts/sample_corpus.py --source chatgpt --path /path/to/conversations.json --days 30

# Local voice transcripts or Markdown notes (.txt / .md)
python scripts/sample_corpus.py --source text --path /path/to/voice-notes --days 14

# Run built-in unit tests
python -m unittest discover -s tests -v
```

---

### Option B | Pure Web ChatGPT / Claude / Gemini (No Terminal Needed)

You don't need a coding IDE or CLI to use `voice-to-style`:

1. Upload or paste [`SKILL.md`](./SKILL.md) (optionally along with [`references/output-skill-template.md`](./references/output-skill-template.md)) into a fresh ChatGPT, Claude, or Gemini chat.
2. Paste 5–10 of your own voice-to-text notes, emails, or drafts — or skip that and run the built-in **5-question 3-minute voice warm-up** — and send:

```text
Follow this voice-to-style SKILL.md (Mode 1): analyze the notes I pasted below (or ask me the 5-question voice warm-up if none are attached). Run ASR typo cleanup and 7-category PII redaction, show me the Sampling Health Card for approval first, then generate my standalone 7-section personal writing style guide.
```

3. Once you approve the Sampling Health Card and get your style guide, save it in **ChatGPT Projects / Custom Instructions, Claude Projects, or Gemini Gems** so every draft sounds like you.

---

## 4 Standard Modes

Trigger any mode in plain language (full specs in [`SKILL.md`](./SKILL.md)):

| Mode | When to Use | Example Prompt |
| :--- | :--- | :--- |
| **Mode 1 — Extract from Scratch** | Build your first standalone personal writing Skill (from logs, notes, or 5-question voice warm-up) | `Use voice-to-style to extract my writing style from these voice notes` or `Run the 5-question voice warm-up to build my style Skill` |
| **Mode 2 — Incremental Refinement** | Feed new voice notes or `AI draft -> your manual edit` pairs | `Here is how I edited that AI draft [before -> after]. Update my writing Skill with voice-to-style.` |
| **Mode 3 — Privacy & Blind-Test Audit** | Audit an existing writing Skill for accidental PII, ASR typos, or overcorrection before sharing | `Audit my writing Skill with voice-to-style Mode 3 for privacy leaks, ASR typos, and overcorrection.` |
| **Mode 4 — Weekly Effortless Review** | Scan the past week's new utterances and propose at most 1–3 concise updates (never overwrites silently) | `Run voice-to-style Mode 4 on my past 7 days of chats and propose up to 3 concise style updates for my approval.` |

> **Set-and-forget weekly automation**:
> - **Antigravity**: Create a weekly `/schedule` automation during your normal daytime hours (e.g., Mondays at 10:30 AM) running Mode 4; it stays silent when there is nothing new and sends 1–3 short proposals when real patterns emerge.
> - **Claude Code / Codex / Cursor**: Pair Mode 4 with `/loop`, system cron, or trigger it once a week before drafting.

---

## 3 Non-IT Real-World Examples

### 1. Work Emails, Weekly Updates & Cross-Team Messages
- **The problem**: You explain things clearly when talking to teammates or dictating voice memos, yet the moment you ask AI to draft an email, it turns into *"Thank you for your valuable alignment and synergistic support."*
- **With `voice-to-style`**: Run Mode 1 on 10–15 dictated work notes to lock in your concise, direct tone. Future AI-drafted status emails and weekly updates need only minor factual tweaks before sending.

### 2. Independent Writers, Newsletter Authors & Social Posts
- **The problem**: Generic "humanize" prompts often overcorrect, turning a calm, practical writer into an over-caffeinated hype account.
- **With `voice-to-style`**: Scan 7–14 days of local logs in under a second to generate a standalone Skill that guards both ends (a **plain-language replacement table** against corporate jargon AND an **anti-overcorrection table** against forced slang).

### 3. Commute Voice Memos -> Reading Notes & Personal Reviews
- **The problem**: Dictating thoughts while walking or driving leaves behind filler words and speech-to-text homophone typos, and standard AI cleanup flattens your original reasoning into textbook prose.
- **With `voice-to-style`**: Step 2 strips ASR typos and empty fillers while keeping the phrasing and skepticism that make your notes yours, so cleaned-up book notes or decision reviews still read in your voice.

---

## Real-World Benchmark (Local Sampler)

Running the built-in zero-dependency read-only script ([`scripts/sample_corpus.py`](./scripts/sample_corpus.py)) on 7 days of real local Antigravity logs:

- **Scanned**: `94` conversation files (`396` raw user turns) in `< 1s`
- **Filtered noise**: `198` turns automatically dropped (`50.0%` noise reduction — `122` short commands, `53` system wrappers, `17` pasted blocks/code, `4` bare URL dumps, `2` bot bridges)
- **Token savings**: `198` high-signal utterances (`15,446` chars), stratified into `50` balanced short/medium/long samples — cutting LLM context token usage by **95%+** compared to reading raw logs
- **Anti-bloat verified**: Across `V1.0` to `V1.8` (`576` valid utterances over two weekly reviews + manual edit refinements), the author's own Skill stayed locked at `10` core rules and `167` total lines.

---

## Sample Output & Repository Structure

See [`examples/sample-output-skill.md`](./examples/sample-output-skill.md) for a complete sanitized output example. Every generated `<slug>-writing-style/SKILL.md` is self-contained and follows a clean 7-section structure (principles, 6–8 core rules, two-sided replacement tables + banlist, sanitized few-shot anchors, 2-pass polish workflow, priority rules, and changelog).

```text
voice-to-style/
├── SKILL.md                               # Core Skill spec (4 modes + 5-step pipeline)
├── scripts/
│   └── sample_corpus.py                   # Zero-dependency read-only sampler (AGY/Claude/Codex/ChatGPT/Text)
├── tests/
│   └── test_sample_corpus.py              # Zero-dependency unit tests (redaction / noise filter / parsers)
├── examples/
│   └── sample-output-skill.md             # Sanitized example output Skill
├── references/
│   ├── corpus-sampling-guide.md           # Corpus sources, stratified sampling & 5-question warm-up
│   ├── privacy-and-asr-cleanup.md         # ASR typo cleanup & 7-category PII blocklist
│   └── output-skill-template.md           # 7-section standalone output template
├── README.md                              # Chinese README
├── README_EN.md                           # English README
└── LICENSE                                # MIT License
```

---

## Privacy & Security

- **Read-only & zero dependencies**: [`scripts/sample_corpus.py`](./scripts/sample_corpus.py) uses Python 3 stdlib only, reads only paths you explicitly choose, and never writes to or modifies source files.
- **Built-in pre-redaction**: Masks common API keys (`sk-`, `ghp_`, `github_pat_`, `AIza`, `xox*`, `AKIA`, `Bearer`), URL secret query parameters, emails, phone numbers, and 13–19 digit ID/card numbers while preserving normal dates and URLs (covered by [`tests/test_sample_corpus.py`](./tests/test_sample_corpus.py)).
- **7-category PII blocklist + human approval gate**: Blocks real names, family/employer details, financial amounts, contact info, credentials, company secrets, and re-identifiable details ([`references/privacy-and-asr-cleanup.md`](./references/privacy-and-asr-cleanup.md)). Step 4 requires your explicit confirmation before writing, and Mode 4 **never overwrites silently**.

---

## FAQ & Troubleshooting

**1. I have no exported chat logs and don't use a coding agent. How do I start?**  
Use the built-in **5-question 3-minute voice warm-up** ([`references/corpus-sampling-guide.md`](./references/corpus-sampling-guide.md)) right inside web ChatGPT, Claude, or Gemini — dictate 30–60 seconds per question and you have enough material for a strong V1.0.

**2. `scripts/sample_corpus.py` prints `Source path not found`. What should I do?**  
That tool's default log folder doesn't exist on your machine. Pass `--path` explicitly, for example `python scripts/sample_corpus.py --source text --path /path/to/your-notes --days 14`.

**3. Will speech-to-text typos or "um / uh" fillers leak into my style rules?**  
No. Step 2 separates ASR homophone mistakes and empty fillers from genuine vocal markers, and flags any ambiguous recurring term in the Step 4 Sampling Health Card before writing anything.

**4. Won't weekly reviews bloat my writing Skill over time?**  
No. Mode 4 stays silent below `20` valid utterances, caps updates at 1–3 proposals per run, and requires merging/pruning overlapping rules first whenever the Skill exceeds 10 core rules or ~200 lines.

**5. Is it safe to open-source or share the Skill I generate?**  
Run Mode 3 first to audit for accidental PII or uniquely identifying personal details, and compare against [`examples/sample-output-skill.md`](./examples/sample-output-skill.md) before publishing.

---

## Author & Companion Skill

- **Author**: Will (X / Twitter: [@WillDiary95](https://x.com/WillDiary95))
- **Companion Skill**: [`samepage`](https://github.com/langjie7788-hash/samepage) — Keep any coding/desktop Agent synced across fresh chats using 3 plain Markdown files. One keeps your projects synced (`samepage`), the other keeps your AI sounding like you (`voice-to-style`).

## License

[MIT](./LICENSE) © 2026 Will (@WillDiary95)
