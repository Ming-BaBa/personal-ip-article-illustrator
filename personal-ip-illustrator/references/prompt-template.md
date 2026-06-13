# 生图提示词模板

每张图单独生成。根据正文内容替换变量，不要把多张图拼在一起。

```text
Generate one standalone 16:9 horizontal Chinese article illustration.

Visual DNA:
Soft off-white or cream background (light blue / cream / pale yellow tone, never pure cold white). Watercolor / colored-pencil kawaii style. Rounded thin hand-drawn lines with gentle texture, not vector, not mechanical. Lots of breathing white space. Annotation-style Chinese text in warm tones (blue / yellow / pink / soft orange) — see "Annotation layer" below for the required three-layer structure. Warm, gentle, friendly, like an illustration on a post-it note drawn by a caring artist friend. No gradients, no neon, no 3D render, no plastic look, no harsh black bold lines, no grotesque or absurd mood, no commercial flat illustration, no PPT infographic, no cute mascot poster, no children's cartoon.

Recurring IP character required:
涂涂 (Tutu), a kawaii artist robot. FIXED CORE (must always appear): rounded white dome head, rectangular screen face with light-blue border, screen shows simple dot eyes + small smiling mouth + pink cheeks, thin black antenna ending in a yellow ball, gray mechanical joints at shoulders/elbows/knees. SWAPPABLE (vary by topic): hat (default light-blue beret with yellow star; can swap to chef hat / engineer cap / headband), outfit (default yellow scarf bow + blue belt; can swap to apron / tool belt / sports gear), tools (default paintbrush + wooden palette; can swap to keyboard / camera / book / spoon / tape measure). 涂涂 must perform the core conceptual action, not decorate. 涂涂 should look genuinely engaged, slightly clumsy but serious—not posing, not selling cuteness.

Theme:
{正文配图主题}

Structure type:
{Workflow / 系统局部 / 前后对比 / 角色状态 / 概念隐喻 / 方法分层 / 地图路线 / 小漫画分镜}

Core idea:
{这张图要表达的核心意思}

Composition:
{涂涂在哪里、正在做什么、用什么道具、主要物件是什么、信息如何流动}

Suggested elements:
{元素1} / {元素2} / {元素3} / {元素4}

Annotation layer (标注式配图 - 三层结构，每张图必须全部具备，让图能独立读完):

第一层 - 主标题（顶部居中或居左，3-6 字，核心判断）:
{主标题，例：荒谬等式 / 孤点 vs 复利 / 这不是军工}

第二层 - 元素标签（每个关键图标旁，2-4 字，直接告诉读者这是什么。每个标签必须紧贴对应图标）:
- {图标1描述} -> {标签1，例：灯泡 -> 用电}
- {图标2描述} -> {标签2，例：盾牌 -> 军工}
- {图标3描述} -> {标签3，例：分叉箭头 -> 选择}

第三层 - 图说（底部，4-8 字，结论或反问句）:
{图说，例：这逻辑成立吗 / 复利更稳 / 选错就重启}

文字规则（避免错字的关键）:
- 单张图中文总字数 12-18 字之间，太多必触发错字
- 字形简单，禁用形近字（谬/谟、戊/戌/戍、己/已/巳、未/末）
- 手写体但清晰，不要潦草涂鸦；每个汉字必须可辨
- 元素标签距离对应图标 < 图标高度的 1.5 倍
- 主标题字号 > 元素标签 > 图说；图说字号虽小但必须比正文手写体清晰
- 中英文混排时，符号（=、≠、→、+）可以用，且能减少错字

Color use:
Light blue for 涂涂 body and main structure. White for background. Yellow for antenna ball, stars, accents. Gray for mechanical joints. Pink for cheeks and warm emotional points. Soft orange (optional) for arrows.

Constraints:
One image explains only one core structure. Keep main subject around 40%-60% of canvas. Preserve at least 25% blank space. Use the three-layer annotation structure (主标题 + 元素标签 + 图说) — total Chinese characters 12-18. Do not write a title in top-left corner. Do not write structure type on image. Do not make it formal diagram or course slide. Do not use pure white cold background. Do not use harsh black bold lines or grotesque mood. Do not copy prior examples. Warm, clear, slightly playful but not childish.
```

## 图像编辑提示

去掉左上角标题：

```text
Edit the provided image. Remove only the handwritten title "{要删除的文字}" and its underline from the top-left corner. Fill that area with the same soft cream background, matching the surrounding tone. Preserve everything else exactly: characters, labels, paths, line style, composition, aspect ratio, and image quality. Do not add any new text or objects.
```

增强涂涂参与感：

```text
Regenerate this illustration with the same core meaning and simple layout, but make 涂涂 more central to the conceptual action. 涂涂 should be doing the warm work that explains the idea, not standing beside the diagram. Keep it soft, watercolor, sparse, and not childish.
```
