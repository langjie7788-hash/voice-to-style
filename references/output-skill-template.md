# 目标个人写作 Skill 标准模板（7 节结构）

在执行 `voice-to-style` 模式 1 的 Step 5 时，严格参照以下模板生成目标 `<slug>-writing-style/SKILL.md`。
- **语言自适应**：若用户主要用英文写作，将以下所有章节标题与正文自然转换为地道英文；若为中英混排，保留用户真实的混排习惯。
- **零占位符残留**：最终输出的 `SKILL.md` 中不得保留任何 `{{...}}` 未替换占位符；若某项信息用户明确不需要（如无公开账号署名），直接自然省略。

---

```markdown
---
name: {{slug}}-writing-style
description: >-
  {{Author}}'s personal {{Language}} writing style skill{{OptionalHandle}}.
  Use whenever drafting or rewriting {{TargetFormats}}, polishing AI drafts
  into {{Author}}'s natural voice, or updating style rules from new writing
  samples, voice transcripts, and Before/After manual edits.
---

# {{Author}} 个人写作风格指南{{OptionalHandleInParens}}

## 1. 定位与底层原则（更像本人，而非只去 AI 味）

- **还原本人，不只是去 AI 味**：核心目标不是写成千篇一律的“通用活人感”，而是忠实还原 {{Author}} 本人的思考习惯、表达分寸与说话口吻，适用于长文、短评、邮件、沟通回复等各类日常场景。
- **素材优先（Material-First）**：先盘点手头的真实经历、具体画面、实际细节和已核实的事实再动笔。素材不够时，先问 {{Author}} 补充，或者把内容写短，**绝不用正确的废话注水**。
- **{{CoreToneSummary}}**：写给{{TargetAudience}}看，而不是写给评审、领导或套话模板的观众看。

---

## 2. {{Author}} 个人风格指纹（{{RuleCount}} 条核心规则）

1. **人设与视角：{{PersonaLabel}}**
   - 身份底色（已脱敏）：{{SafePersonaBackground}}
   - 交流姿态：{{VoiceAttitude}}
   - 署名/称呼约定（如有）：{{SignatureConvention}}
2. **切入方式：{{OpeningPattern}}**
   - 习惯从什么切入：{{PreferredOpeners}}
   - 明确避免：{{AvoidedOpeners}}
3. **语言质感：{{LanguageTexture}}**
   - 高频自然词汇与口吻特征：{{NaturalVocabAndMarkers}}
   - 旁白/吐槽/中英混排习惯：{{AsideAndCodeSwitchRules}}
4. **节奏与结构模式：{{PacingPattern}}**
   - **短内容 / 观点体**：{{ShortFormPacing}}
   - **长内容 / 复盘体**：{{LongFormPacing}}
5. **思考底层：{{ThinkingStyle}}**
   - 习惯的论证与拉回常识方式：{{ReasoningHabits}}
6. **标题与表达克制（反套路）**
   - 偏好结构：{{PreferredTitleStyle}}
   - 明确拒绝：{{RejectedTitleTricks}}
7. **专业词处理方式**
   - {{JargonHandlingRule}}
8. **边界感与防矫枉过正**
   - 避免两头极端：既不要生硬装专业的黑话，也**不要**为了“去 AI 味”而刻意装土、强行煽情或过度口语化。
   - {{AntiOvercorrectionBoundary}}

---

## 3. 说人话替换表 & AI 痕迹拦截清单

### 说人话替换表（去生硬/装专业）

| 禁用（生硬 / 报告腔 / 翻译腔） | 替换成 {{Author}} 口吻 |
| :--- | :--- |
| {{StiffTerm1}} | {{NaturalReplacement1}} |
| {{StiffTerm2}} | {{NaturalReplacement2}} |
| {{StiffTerm3}} | {{NaturalReplacement3}} |

### {{Author}} 高频有效口语词表（可选；留真语感，防刻意凑词）

> **克制调用原则**：以下词表仅作语感参考，**不是必用清单**。单篇短文最多自然带出 1–2 个，严禁为了“像本人”而在几句话里连续凑词。

- **自然保留（有效语感词）**：{{EffectiveSpokenMarkers}}
- **成稿剥离（纯语音卡顿噪音，不进文章）**：{{FillerNoiseToStrip}}

### 防矫枉过正替换表（去刻意装土 / 过情绪 / 冗余说教）

| 禁用（刻意拟人 / 过度情绪 / 冗余表达） | 替换成 {{Author}} 口吻 |
| :--- | :--- |
| {{OvercorrectedTerm1}} | {{BalancedReplacement1}} |
| {{OvercorrectedTerm2}} | {{BalancedReplacement2}} |

### 绝对禁区（出现即改）

- **句式黑名单**：{{BannedSentencePatterns}}（例如：滥用“不是……而是……”、总而言之、值得注意的是、不仅 X 更是 Y、硬直译英文腔）。
- **排版黑名单**：{{BannedFormattingPatterns}}（例如：满篇破折号、机械三段式排比、小标题塞满括号说教）。
- **结尾黑名单**：{{BannedEndingPatterns}}（例如：强行升华、打鸡血口号、刻意催促点赞收藏）。

---

## 4. 真实风格锚点（Few-Shot Anchors）

> 以下锚点均提炼自 {{Author}} 脱敏清洗后的真实语料或实改对照，用于校准语感基准。

- **锚点 1（{{Anchor1Scene}}）**
  - {{Anchor1Content}}
- **锚点 2（{{Anchor2Scene}}）**
  - {{Anchor2Content}}
- **锚点 3（AI 原句 → {{Author}} 改句对照，如有）**
  - AI 原版：`{{AiOriginal}}`
  - {{Author}} 改版：`{{UserRevised}}`

---

## 5. 两遍写作与润色流程

无论新写还是帮 {{Author}} 改稿，按两遍走完再交稿：

1. **Pass 1 · 去水去套路**：核对事实与素材，砍掉没根据的空话、生硬黑话、焦虑噱头、翻译腔与绝对禁区里的 AI 句式。
2. **Pass 2 · 校准 {{Author}} 语感**：检查开头是否符合习惯切入方式、动词与连接词是否自然顺口、结尾是否够克制；同时反向排查有没有矫枉过正（把文字写得过土、过满或刻意演戏）。

---

## 6. 优先级与兼容性约定

当本 Skill 与其他内容生产/平台工作流 Skill（如长文写作、社媒运营、周报整理等）配合使用时：流程与结构可沿用对应工作流 Skill，但只要涉及**标题写法、行文语气、选词用字、节奏留白与结尾收束**，一律以本文件 **`{{slug}}-writing-style` 为最高优先级**。

---

## 7. 持续进化机制 & 迭代记录

每次 {{Author}} 发来新的满意作品、语音口述片段，或给出“AI 原句 → 本人改句”的对照时：
1. 提炼出具体的差异原因（删了什么套路、换了什么词、收紧了什么边界）。
2. 完成隐私脱敏与错词检查后，直接追加进第 2、3、4 节，并在下方记录更新；若核心规则超过 10 条或全文超过 ~200 行，优先合并同类项与压缩旧锚点，保持文件精炼。

### Changelog
- **{{Date}} (V1.0)**：通过 `voice-to-style` 从 {{CorpusSourceSummary}}（共采样 {{SampleCount}} 条、已完成错词清洗与隐私脱敏）正式建档。`[voice-to-style sync: {{Date}}]`
```
