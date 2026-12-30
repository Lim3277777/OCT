<p align="center"><img src="skills/oct/assets/oct.png" width="138" alt="OCT"></p>

<h1 align="center">OCT · Organic Chemistry Tutor</h1>

<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong></p>

刷题时，最难查的往往是题目里一根没写反应名的箭头。你看得出哪边是原料、哪边是产物，却不知道该搜什么。

把题目截图发给装有 OCT 的 AI 助手，直接问「这两个碳怎么连上的？能把机理画出来吗？」下面两道英国化学奥赛（UKChO）真题，一道要从产物反推原料，另一道要从原料推产物。两题的关键都是找出新形成的那根碳碳键。

## E 里有两个酰胺，该从哪边拆？

[2026 年第 2(g) 问](https://edu.rsc.org/download?ac=546364#page=4)给出了 Passerini 反应的通式，要求从产物 E 反推三种原料。把通式和 E 放在一起看，有个很容易看错的地方。

<p align="center"><img src="docs/images/ukcho-2026-2g.png" width="780" alt="英国皇家化学会 UKChO 2026 原题节选。羧酸、异腈和羰基化合物反应，要求从 E 反推这三种原料。"></p>

> 通式里的酰胺在右边，E 的右边也有个酰胺。为什么答案把右边这一整块都保留了？能画一下机理吗？

先找 E 里向下连着乙酰氧基（–OCOCH₃）的那个 CH。**跟它直接相连的酰胺羰基在左边。** 右边那个羰基和它之间还隔着一个碳和一个氮。

为什么要找这两个挨着的碳？把这个 CH 右边整段暂时记作 R′，包括右侧酰胺和双环。这样就能看清三个原料是怎么接起来的。

<p align="center"><img src="docs/images/passerini-addition.png" width="750" alt="左图中环丙基异腈的末端碳进攻醛的羰基碳。右图中乙酸根进攻腈鎓离子的碳，碳氮三键的一对电子移到氮上。"></p>

1. 异腈末端的碳用孤对电子进攻醛的羰基碳。**这一步把两个碳连在了一起。** 醛的氧从乙酸得到一个质子，变成羟基。
2. 异腈的碳现在连着带正电的氮。乙酸根的氧进攻这个碳，碳氮三键中的一对 π 电子移到氮上。

<p align="center"><img src="docs/images/passerini-rearrangement.png" width="650" alt="重排前后，乙酰基从上方的氧转移到下方的羟基氧。上方的氧成为酰胺羰基氧。"></p>

再看上图左边的乙酰基（CH₃CO–）。它从上面的氧转移到下面的羟基氧。上面的氧留在原来的碳上，形成 C=O，氮得到一个质子。这样，**异腈的碳变成酰胺羰基碳，醛的碳变成带乙酰氧基的 CH**。两者之间的键一直保留着。

> 那我在 E 上具体该断哪两根键？

先断刚才形成的 C–C 键，再断下方的 O–C(=O)CH₃ 键，把氧留在 CH 上。这个碳带着一个氢，恢复 C=O 后得到醛。左边的酰胺羰基碳和氮重新组成 –N⁺≡C⁻，得到环丙基异腈。乙酰基对应乙酸。把 R′ 展开，就得到下面三种原料。

<p align="center"><img src="docs/images/passerini-reactants.png" width="775" alt="从左到右为环丙基异腈、保留原有酰胺和双环的醛、乙酸。"></p>

对照[官方答案](https://edu.rsc.org/download?ac=546365#page=4)，注意三元环直接连的是氮。若写成环丙基–C≡N，就画成了腈。

<details>
<summary>这条机理是题目给的吗？</summary>

试卷给出了通式，评分标准列出三种原料。弯箭头采用文献提出的[经腈鎓离子的路径](https://pubmed.ncbi.nlm.nih.gov/25974627/)，省略了协助质子转移的其他酸分子。第二张机理图只画了[重排](https://pmc.ncbi.nlm.nih.gov/articles/PMC10107905/)前后的结构。

</details>

## 两分子丁醛缩合，为什么主链只有六个碳？

[2020 年第 3(e) 问](https://edu.rsc.org/download?ac=515424#page=6)只给了一条缩合通式和几组数据。这道题里的 E 和上一题无关。

<p align="center"><img src="docs/images/ukcho-2020-3e.png" width="780" alt="英国皇家化学会 UKChO 2020 原题节选。两分子 E 在 NaOH 作用下生成 F 和水，给出分子式、红外和核磁数据。"></p>

E 的分子式是 C₄H₈O。9.7 ppm 的信号来自醛氢，裂分为三重峰，说明旁边的碳上有两个氢。再看 0.9 ppm 的三氢三重峰，另一端是 CH₃CH₂–。拼起来就是丁醛 CH₃CH₂CH₂CHO。

> 丁醛我认出来了。两条四碳链连在一起，我画成了一条八碳链。到底是哪两个碳在反应？

把上面那分子的醛基碳记作 1 号。OH⁻ 从它旁边的 **2 号碳**夺走一个质子，形成烯醇负离子。图中三根弯箭头表示同一步里的电子转移。

<p align="center"><img src="docs/images/aldol-addition.png" width="620" alt="上方烯醇负离子的 α 碳与下方丁醛的羰基碳成键。产物中央竖直的单键是新键。"></p>

右图中间那根竖线就是新键。它把上面的 **2 号碳**和下面的**醛基碳**连在了一起。下面的氧带负电，从水中得到一个质子后就形成羟基。这个过程叫[羟醛加成](https://openstax.org/books/organic-chemistry/pages/23-1-carbonyl-condensations-the-aldol-reaction)。

<p align="center"><img src="docs/images/aldol-loss.png" width="675" alt="β-羟基醛脱水后，中间竖直的单键变成双键，右上方的醛基保留。"></p>

接下来，碱再从 2 号碳夺走一个质子。形成的烯醇负离子消去 OH⁻，刚才的竖线就变成双键。整个过程净[脱去一分子水](https://openstax.org/books/organic-chemistry/pages/23-3-dehydration-of-aldol-products-synthesis-of-enones)。

从右上角的醛基碳开始，沿双键往下数，再往右数到末端，一共六个碳。左上角剩下的两个碳仍连在 2 号碳上，正好是乙基。于是 F 是 **2-乙基己-2-烯醛**，八个碳一个也没少。[官方答案](https://edu.rsc.org/download?ac=515426#page=6)也接受另一种双键构型。

## 怎么用 OCT

把题目截图、反应式或自己画的机理发给 AI 助手。可以让它完整解题，也可以只问一句。

- “先别告诉我产物，提示一下第一根弯箭头从哪里出发。”
- “我画到这里多了一个正电荷。哪一步出了问题？”
- “这一步为什么要先加酸？把中间体画出来。”

[Skill](skills/oct/SKILL.md) 告诉助手怎样回答不同的提问。[MCP 工具](skills/oct/references/drawing.md)负责画结构和弯箭头，检查所画的电子转移能否解释键级和电荷的变化。可以把讲解保存为可离线阅读的网页。

### 在 Codex 中安装

先安装 [uv](https://docs.astral.sh/uv/) 和 [Codex CLI](https://developers.openai.com/codex/cli/)。在 macOS 或 Linux 上运行以下命令。

```sh
git clone https://github.com/Lim3277777/OCT.git
cd OCT
uv venv --python 3.11
uv pip install .
codex mcp add oct -- "$PWD/.venv/bin/oct-tutor"
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/oct" "$HOME/.agents/skills/oct"
```

保留这个目录，打开新对话，附上题图并输入 `$oct 请画出通式里的机理，再用它解释 E 该从哪里拆。`

其他支持 Skill 和 MCP 的助手可以加载[整个 Skill 目录](skills/oct)，再把 `.venv/bin/oct-tutor` 的绝对路径注册为 stdio 服务。Windows 下使用 `.venv\Scripts\oct-tutor.exe`。

<details>
<summary>图的来源与测试方法</summary>

两张原题截图节选自英国皇家化学会发布的 UKChO 试卷，仅裁去无关内容。截图及其改编部分沿用原卷的 CC BY-NC-SA 许可。作者名单和许可见 [2026 年第 15 页](https://edu.rsc.org/download?ac=546364#page=15)与 [2020 年第 14 页](https://edu.rsc.org/download?ac=515424#page=14)。

学生提问为示例。本文的机理和答案图用 ChemDraw 单独排版绘制。开源版默认使用 RDKit 预览，无需安装 ChemDraw，自动排版与本文插图会有差异。

[这两道题的测试](tests/test_ukcho.py)用甲基代表第一题中不参与反应的 R′，固定每幅弯箭头图的反应物和产物，再逐根删去或反转弯箭头。两个例子共有 8 根弯箭头，16 种错误都能检出。这个检查能发现电子去向和给定结构之间的矛盾，不能单独证明反应实际经过哪条路径。

在仓库根目录运行 `.venv/bin/python -m unittest discover -s tests` 即可复现。

</details>

[代码采用 MIT 许可证](LICENSE)
