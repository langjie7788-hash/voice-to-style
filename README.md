# Voice-to-Style

> **你跟 AI 说的每一句话、打的每一个字，都在沉淀成更像你自己的专属 Agent。**  
> 中文文档 | [English](./README_EN.md)
>
> 一个零依赖的开源 Agent Skill：把**去 AI 味**、**个人专属语言风格沉淀**与**每周无感进化**合在一起。从你日常的语音转写、聊天记录和改稿对照里自动采样、清洗识别错词与隐私，输出独立可移植的个人写作 Skill（`SKILL.md`）。兼容 **Antigravity、Claude Code、Codex、Cursor**，也支持**纯网页版 ChatGPT / Claude / Gemini** 复制粘贴使用。

---

## 同题三栏盲测：裸 AI vs 通用去 AI 味 vs 个人风格 Skill

同一句原始口述素材：「这个工具功能挺多，但普通人平时真用得上的也就两三个，我试了一周把其他花哨功能全关了。」

| 写法 | 生成效果 | 体感差异 |
| :--- | :--- | :--- |
| **裸 AI 输出** | “总而言之，这不仅是一款功能全面的效率工具，更能显著赋能个人工作流，降低日常操作的心智负担。” | 典型套话与官腔 |
| **通用去 AI 味** | “兄弟们这玩意简直绝了，吊打同类工具！别看功能多，直接闭眼冲核心功能就完事了！” | 矫枉过正，刻意装土 / 硬演松弛 |
| **`voice-to-style` 个人 Skill** | “这个工具自带上百个小功能，普通人平时其实根本用不到那么多。我自己试了一周，把最常用的两三个留下来，其他全关了，反而顺手得多。” | 平视、克制、像真人自己写的 |

> 市面上没有开箱就 100% 懂你的完美模型。与其每隔两周焦虑换新模型，不如把你平时真实说过的每一句话，慢慢沉淀成 AI 看得懂的个人风格说明书。

---

## 工作流一览

```mermaid
flowchart LR
    Sources["多源语料: 本地对话 / ChatGPT导出 / 语音笔记 / 5题口述"] --> Sampler["Step 1: sample_corpus.py 只读分层采样 (省95%+ Token)"]
    Sampler --> Clean["Step 2: ASR错词清洗 + 7类隐私脱敏"]
    Clean --> Extract["Step 3: 6维度提取个人风格指纹"]
    Extract --> Gate["Step 4: 采样体检卡 (人工确认闸门)"]
    Gate --> Output["Step 5: 生成独立 7 节 SKILL.md (核心规则防膨胀)"]
    Output --> Evolve["模式 2 / 模式 4: 改稿对照 & 每周 1-3 条增量提案"]
    Evolve --> Gate
```

---

## 10 秒上手（桌面 Agent 与纯网页版全支持）

### 方式 A｜桌面 AI Agent（Antigravity / Claude Code / Codex / Cursor）

#### 1. 最省事：直接让你的 Agent 自己装
把本仓库地址发给 Antigravity、Claude Code、Codex 或 Cursor，说一句：

```text
帮我把 https://github.com/langjie7788-hash/voice-to-style 安装成全局 skill voice-to-style（保留 scripts/、references/ 和 examples/）。
```

#### 2. 手动安装
将整个 `voice-to-style/` 文件夹放到对应 Agent 的全局或项目 Skills 目录：
- **Antigravity (AGY)**：`~/.gemini/config/skills/voice-to-style/`
- **Claude Code**：`~/.claude/skills/voice-to-style/`（或项目内 `.claude/skills/voice-to-style/`）
- **Codex / 通用 Agent**：`~/.agents/skills/voice-to-style/`
- **Cursor**：`.cursor/skills/voice-to-style/`

#### 3. 直接试跑内置只读采样脚本（Python 3 标准库，零安装依赖）
```bash
# Antigravity 本地对话（默认 ~/.gemini/antigravity/brain）
python scripts/sample_corpus.py --source antigravity --days 7 --max-samples 50

# Claude Code 本地对话（默认 ~/.claude/projects）
python scripts/sample_corpus.py --source claude --days 14 --max-samples 50

# Codex 本地对话（默认 ~/.codex/sessions）
python scripts/sample_corpus.py --source codex --days 14 --max-samples 50

# ChatGPT 导出的 conversations.json
python scripts/sample_corpus.py --source chatgpt --path /path/to/conversations.json --days 30

# 本地语音转写或 Markdown 笔记目录（.txt / .md）
python scripts/sample_corpus.py --source text --path /path/to/voice-notes --days 14

# 跑一遍内置单元测试验证环境
python -m unittest discover -s tests -v
```

---

### 方式 B｜纯网页版 ChatGPT / Claude / Gemini（零代码复制粘贴）

不用装任何桌面客户端，也不用跑脚本，打开浏览器就能用：

1. 把本仓库的 [`SKILL.md`](./SKILL.md)（可选附带 [`references/output-skill-template.md`](./references/output-skill-template.md)）作为附件上传，或直接粘贴进 ChatGPT / Claude / Gemini 对话框。
2. 顺手贴上 5–10 段你平时发过的语音转写、工作消息或满意草稿（手头没有记录也完全没关系，直接让它启动内置的「5 题 3 分钟语音快采」），发送下面这句话：

```text
请严格按这份 voice-to-style 的 SKILL.md 执行模式 1：先分析我贴的语料（如果没有语料，先给我出 5 个日常语音快采问题让我口述），完成 ASR 错词清洗、7 类隐私脱敏并出示「采样体检卡」给我确认，确认后再输出我独立的 7 节个人写作风格指南。
```

3. 确认体检卡并拿到成品后，把这份个人写作风格指南放进 **ChatGPT Projects / Custom Instructions、Claude Projects 或 Gemini Gems**，以后写邮件、写文章、回消息就能直接沿用你的真实语气。

---

## 4 大日常使用模式

直接用自然语言触发即可（完整执行细则见 [`SKILL.md`](./SKILL.md)）：

| 模式 | 适用场景 | 直接这样跟 AI 说 |
| :--- | :--- | :--- |
| **模式 1｜从零建档** | 首次提取个人写作 Skill（支持日志采样或 5 题语音快采） | `用 voice-to-style 从我导出的聊天记录 / 语音备忘录提炼个人写作 Skill` 或 `我没历史记录，给我出 5 道题口述建风格` |
| **模式 2｜改稿进化** | 平时手动改完 AI 草稿，顺手沉淀新习惯 | `我把刚才那段 AI 草稿改成了这样：[原句 → 改句]，用 voice-to-style 沉淀进我的写作 Skill` |
| **模式 3｜体检与盲测** | 开源前查隐私/错词，或怀疑 AI 写得太装/太土 | `用 voice-to-style 体检一下我的写作 Skill，检查隐私、错词和矫枉过正，顺便做一次盲测对照` |
| **模式 4｜每周无感复盘** | 定期增量扫描最近新语料，输出 1–3 条极简提案 | `用 voice-to-style 模式 4 复盘我过去 7 天的新语音/对话语料，给我不超过 3 条的风格增量提案，确认后再更新` |

> **搭配定时任务实现真正无感沉淀**：
> - **Antigravity**：使用 `/schedule`（或内置自动化）创建每周定时任务（建议设在平时大概率开机的白天时段，如每周一 10:30），无明显新特征时自动静音跳过，有发现时推送 1–3 条提案等你 10 秒确认合入。
> - **Claude Code / Codex / Cursor**：配合 `/loop`、系统 cron，或在每周写长文前顺手触发一次模式 4。

---

## 3 个非程序员日常实战场景

### 场景 1｜职场打工人写周报、工作邮件与跨部门沟通
- **常见麻烦**：平时开语音跟同事沟通或跟 AI 梳理项目，表达其实干脆利落；但一让 AI 代写邮件和周报，立刻变成“感谢您的宝贵支持、协同推进闭环”。
- **怎么用 `voice-to-style`**：挑 10 几段自己平时语音转写的项目记录跑一遍模式 1，让它抓住你“直说重点、不客套”的分寸。以后让 AI 写周报和回复邮件，基本改两三个数字就能直接发。

### 场景 2｜普通创作者 / 副业博主写长文与短评
- **常见麻烦**：单靠市面上通用的“去 AI 味”提示词，经常用力过猛，把克制平实的普通人写得像夸张带货博主。
- **怎么用 `voice-to-style`**：用内置脚本 1 秒扫描最近 7–14 天的本地对话记录，生成的个人 Skill 同时锁住「说人话替换表（去装专业）」和「防矫枉过正替换表（去硬装土）」两条边界，每周再花 10 秒看一眼模式 4 提案，越用越顺手。

### 场景 3｜通勤语音备忘录整理读书笔记与个人复盘
- **常见麻烦**：散步或开车时用语音输入法随口记了不少想法，但转出来的文字夹满“嗯、那个”和同音错字，直接丢给 AI 润色又常被改成教科书腔。
- **怎么用 `voice-to-style`**：先自动剔除 ASR 识别错词和无意义卡顿，只保留你真正常用的转折词和判断习惯；以后整理读书笔记、买房/消费对比或年度复盘时，成稿读起来依然像你自己说的。

---

## 真实本机实测数据（零依赖只读脚本）

对最近 7 天本地真实 Antigravity 对话记录实跑 [`scripts/sample_corpus.py`](./scripts/sample_corpus.py)（Python 标准库、纯只读、绝不改源文件）：

- **扫描规模**：`< 1 秒` 扫描 `94` 个对话文件，提取 `396` 条原始用户发言
- **自动降噪**：直接过滤 `198` 条噪音（**降噪率 `50%`**，含短指令 `122` 条、系统封装 `53` 条、粘贴文本/代码块 `17` 条、纯甩链接 `4` 条、Bot 转发 `2` 条）
- **Token 节省**：净留 `198` 条高信号本人语料（`15,446` 字），分层均匀抽取 `50` 条喂给 AI，对比直接让 AI 硬啃 94 个含工具调用与 AI 回复的原始日志，**节省 95%+ 上下文 Token**
- **防膨胀验证**：作者自用版本从 `V1.0` 连续迭代至 `V1.8`（历经两轮合计 `576` 条有效语料周度复盘 + 多次手动实改），核心规则始终锁在 `10` 条、全文稳定在 `167` 行，绝不越用越臃肿。

---

## 生成的个人 Skill 长什么样与目录结构

完整脱敏成品样例可直接查看 [`examples/sample-output-skill.md`](./examples/sample-output-skill.md)。最终生成的 `<your-name>-writing-style/SKILL.md` 完全独立，包含标准 7 节：定位与底层原则、个人风格指纹（6–8 条规则）、说人话替换表 + 防矫枉过正替换表 + AI 痕迹禁区、真实风格锚点、两遍写作与润色流程、优先级约定、持续进化机制与 Changelog。

```text
voice-to-style/
├── SKILL.md                               # 核心执行规范（4 大模式 + 5 步流水线）
├── scripts/
│   └── sample_corpus.py                   # 零依赖只读分层采样脚本（原生支持 AGY/Claude/Codex/ChatGPT/Text）
├── tests/
│   └── test_sample_corpus.py              # 零依赖单元测试（脱敏 / 降噪 / 多源解析）
├── examples/
│   └── sample-output-skill.md             # 脱敏成品样例（5 秒看懂生成的个人 Skill 长什么样）
├── references/
│   ├── corpus-sampling-guide.md           # 语料来源、分层采样与 5 题语音快采指南
│   ├── privacy-and-asr-cleanup.md         # ASR 错词清洗与 7 类隐私零泄露清单
│   └── output-skill-template.md           # 生成目标个人写作 Skill 的 7 节标准模板
├── README.md                              # 中文说明
├── README_EN.md                           # English README
└── LICENSE                                # MIT 开源协议
```

---

## 隐私与安全护栏

- **纯只读、零外部依赖**：[`scripts/sample_corpus.py`](./scripts/sample_corpus.py) 仅使用 Python 3 标准库，只读取你明确指定的路径，绝不修改任何原始对话或笔记文件。
- **脚本级敏感信息预脱敏**：自动掩码常见 API Key（`sk-`、`ghp_`、`github_pat_`、`AIza`、`xox*`、`AKIA`、`Bearer`）、URL 中的密钥参数、邮箱、手机号与 13–19 位卡号/证件号，同时精准保留正常日期与普通链接（由 [`tests/test_sample_corpus.py`](./tests/test_sample_corpus.py) 单测覆盖）。
- **7 类隐私硬拦截 + 人工确认闸门**：按 [`references/privacy-and-asr-cleanup.md`](./references/privacy-and-asr-cleanup.md) 拦截真实姓名、亲友/公司信息、财务金额、联系方式、凭证密钥、商业机密与可反向定位细节；任何写盘前都必须先过 Step 4 采样体检卡确认，模式 4 周度复盘**严禁静默覆写**。

---

## 常见问题（FAQ）

**1. 我没有导出过聊天记录，也没用过本地 Agent，怎么冷启动？**  
完全不需要历史日志。直接用纯网页版或桌面 Agent 触发内置的「5 题 3 分钟语音快采」（见 [`references/corpus-sampling-guide.md`](./references/corpus-sampling-guide.md)），开手机或电脑语音输入法随便聊 5 个日常问题，3 分钟就能生成高质量的 V1.0。

**2. 跑 `scripts/sample_corpus.py` 报错 `Source path not found` 怎么办？**  
说明对应工具的默认日志目录在你电脑上不存在。加上 `--path` 指定实际文件或目录路径即可，例如本地笔记目录用 `python scripts/sample_corpus.py --source text --path /你的笔记文件夹 --days 14`。

**3. 语音转文字里的错别字和“嗯、啊”会被当成我的个人风格吗？**  
不会。Step 2 会严格区分“ASR 同音错词 / 无意义卡顿”和“真正有辨识度的个人语感词”，拿不准的高频词会在 Step 4 采样体检卡里单独列出来等你确认，绝不盲目入库。

**4. 每周复盘会不会让写作 Skill 越积越长、撑爆上下文？**  
不会。模式 4 设有 `< 20` 条有效发言静音阈值、单次最多 1–3 条增量提案，并且只要规则超过 10 条或全文超过约 200 行，第 1 条提案强制先做同类项合并瘦身。

**5. 想把自己生成的个人写作 Skill 分享或开源给别人看，安全吗？**  
分享前建议用模式 3 跑一遍隐私与错词体检，确认没有残留可反向定位的个人细节，再参考 [`examples/sample-output-skill.md`](./examples/sample-output-skill.md) 的脱敏颗粒度检查一遍。

---

## 作者与配套开源

- **作者**：Will（X / Twitter：[@WillDiary95](https://x.com/WillDiary95)）
- **配套开源 Skill**：[`samepage`](https://github.com/langjie7788-hash/samepage) — 用 3 个本地 Markdown 文件让 AI 跨新对话不失忆。一个管项目进度同步（`samepage`），一个管个人表达风格沉淀（`voice-to-style`）。

## License

[MIT](./LICENSE) © 2026 Will (@WillDiary95)
