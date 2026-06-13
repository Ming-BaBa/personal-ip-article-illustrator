# Personal IP Illustrator

![Personal IP Illustrator](docs/hero.png)

> 把中文内容里的判断、流程、状态和隐喻，变成一张张水彩 kawaii、温暖清爽的正文配图。
>
> 16:9 横版 | 默认涂涂 IP（艺术家机器人，可自定义） | 水彩 / 彩铅 | 浅蓝 + 白 + 黄 + 粉 | Codex / Claude Skill

---

## 这个仓库是什么

Personal IP Illustrator 是一个 Codex / Claude Code Skill，用来指导 AI Agent 为中文文章、帖子、博客、Notion 文档、方法论内容生成正文配图。

默认视觉 IP 是"涂涂"：一个水彩 kawaii 艺术家机器人。涂涂不是吉祥物，不是贴纸，也不是站在角落里的装饰物，而是正在认真参与画面核心动作的温暖创作者。开箱即用——下载后无需任何配置就能用涂涂 IP 直接生成配图。如果你想换成自己的个人 IP（比如小白猫、棕熊设计师等），只需改一个文件，见下方「自定义个人 IP」一节。

一句话：**让 AI 不只是"配一张图"，而是把内容里的一个关键认知动作画出来。**

---

## 效果展示

每张图都用「三层中文标注」结构——顶部主标题、元素旁标签、底部图说。图能脱离文章独立读懂，扫一眼就 get 到核心论点。

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <img src="docs/showcase-1.png" alt="荒谬等式" />
      <br><sub>「荒谬等式」类——把两个不相关的概念用等号强行连接，配图让论点可见</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <img src="docs/showcase-2.png" alt="好产品绕不开黑名单" />
      <br><sub>「矛盾翻转」类——好产品和黑名单并列，制造认知冲突</sub>
    </td>
  </tr>
</table>

涂涂在每张图里都承担核心动作（不是装饰），举着牌子、挠头疑惑、推着小车——画里的"判断者"。

---

## 适合谁用

特别适合：

- 写中文内容，需要正文配图的人
- 做知识型、方法论、AI 工作流内容的人
- 想把抽象判断画成具体温暖隐喻的人
- 想要一种比 PPT 信息图更暖、更亲切、更有识别度的配图风格的人

不适合：

- 想要商业插画、品牌 KV 或精致扁平插画的人
- 想要 PPT 信息图、复杂架构图或流程图的人
- 想要儿童卡通、表情包风格的人
- 想把大量正文塞进一张图里的人

---

## 视觉风格

- 浅色背景（米白 / 奶油 / 淡蓝 / 淡黄），不要纯白冷感
- 水彩 / 彩铅手绘质感，圆润细线
- 大量留白，主体占 40%-60%
- 浅蓝主 + 白基底 + 黄点缀 + 粉腮红 + 暖橙（备选）
- 一张图只表达一个核心动作、结构、状态或隐喻
- 涂涂必须参与核心动作
- 温暖、亲切、有创意，但不幼稚

---

## 安装

克隆仓库：

```bash
git clone <你的仓库地址>
cd personal-ip-illustrator
```

复制 skill 到 Codex skills 目录：

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R ./personal-ip-illustrator "${CODEX_HOME:-$HOME/.codex}/skills/"
```

或者复制到 Claude Code skills 目录：

```bash
mkdir -p "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills"
cp -R ./personal-ip-illustrator "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/"
```

使用：

```text
Use $personal-ip-illustrator 为这篇中文内容设计并生成 5 张涂涂水彩配图。
```

---

## 怎么用

### 只做配图规划

```text
Use $personal-ip-illustrator 先不要生图。
请分析下面这篇内容哪里值得配图，输出 5 张左右的 shot list。
每张图写清楚：放在哪段后、主题、核心意思、结构类型、涂涂在做什么、建议中文标注词。

<粘贴内容>
```

### 直接生成正文配图

```text
Use $personal-ip-illustrator 把下面这篇内容生成 4 张涂涂水彩配图。
要求：16:9 横版、浅色背景、水彩 / 彩铅手绘、涂涂承担核心动作。

<粘贴内容>
```

### 为单个概念生成一张图

```text
Use $personal-ip-illustrator 为"信任不是喊出来的，而是一块证据一块证据铺过去"生成一张正文配图。
画面要温暖但清爽，涂涂必须承担核心动作。
```

更多示例见 [examples/prompts.md](examples/prompts.md)。

---

## 自定义个人 IP

默认 IP 是涂涂（水彩 kawaii 艺术家机器人），开箱即用。如果你想换成自己的个人 IP（小白猫、棕熊设计师、女孩程序员、抽象几何小人等），只需改 1 个文件：

### 步骤

1. **编辑 `personal-ip-illustrator/references/tutu-ip.md`**

   这个文件定义了 IP 的全部视觉特征。把它替换成你自己的 IP 定义即可。模板结构（保留，内容全换）：

   ```markdown
   # <你的 IP 名字>

   ## 角色定义
   <一句话说清是什么风格、什么身份、用于什么场景>

   ## 固定内核（每张图都必须出现）
   - <列出每张图都必须保留的核心视觉特征>
   - <例如：白色短毛 + 黑色眼罩 + 圆耳朵 + 粉色鼻子>

   ## 可换部分（按文章主题适配）
   - 头饰：默认 X；可换 Y、Z
   - 服装：默认 X；可换 Y、Z
   - 道具：默认 X；可换 Y、Z
   - 配色点缀：默认 X；可按主题加 Y

   ## 性格
   - <3-4 条性格关键词>
   ```

2. **（可选）改名触发词**

   如果你想让 Skill 在 prompt 里也用你的 IP 名字而不是「涂涂」，编辑 `personal-ip-illustrator/SKILL.md` 的 `description` 字段，把所有「涂涂」替换成你的 IP 名。

3. **生成几张校准样片**

   用你的新 IP 跑 3-5 张图，确认视觉效果稳定。把样片放到 `personal-ip-illustrator/assets/examples/`，覆盖原有涂涂样片。

### 注意事项

- **固定内核 vs 可换部分的区分是关键**。固定内核 = 每张图必须出现的核心识别特征（去掉就不像你的 IP 了）；可换部分 = 按主题变化的服装/道具。这两个分层不要混。
- **性格描述会影响 AI 给 IP 安排的动作**。如果你写「爱钻研」，AI 会安排 IP 在做实验、看书；如果你写「爱跑跳」，AI 会安排 IP 在跳跃、奔跑。
- **保持视觉简洁**。IP 设计越复杂，AI 生成时越容易出错（细节丢失、特征漂移）。3-5 个固定特征最佳。

---

## 目录结构

```text
.
├── README.md
├── LICENSE
├── NOTICE.md
├── docs/                          # README 用图
│   ├── hero.png
│   ├── showcase-1.png
│   └── showcase-2.png
├── assets/                       # 作者二维码等（可选）
├── examples/                     # GitHub 演示
│   ├── images/
│   └── prompts.md
└── personal-ip-illustrator/      # 真正要装的 skill
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    ├── assets/
    │   └── examples/             # 风格校准样片（你生成后填入）
    └── references/
        ├── style-dna.md
        ├── tutu-ip.md            # 默认涂涂 IP 定义（可替换为自定义 IP）
        ├── composition-patterns.md
        ├── prompt-template.md
        └── qa-checklist.md
```

真正需要安装的是子目录 `personal-ip-illustrator/`。根目录的 README、LICENSE、NOTICE 和 examples 是 GitHub 分享文档。

---

## 注意事项

- 图片里的中文文字越短越稳定。
- 每张图只讲一个核心结构，不要把内容做成说明书。
- 涂涂必须承担核心动作；如果去掉涂涂画面仍完全成立，说明涂涂太装饰了。
- 示例图只用于校准线条质感、留白、颜色克制和涂涂参与方式，不要复刻构图。
- AI 图像模型可能出现错字、幻觉标签、风格漂移或多余标题，生成后需要检查。
- 如果中文错字严重，优先减少标注词并重生成。

---

## 致谢

仓库结构灵感来自 [Ian Xiaohei Illustrations](https://github.com/helloianneo/ian-xiaohei-illustrations)（MIT License）。

---

## License

MIT License. See [LICENSE](LICENSE).
