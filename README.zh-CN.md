<p align="center"><img src="skills/oct/assets/oct.png" width="138" alt="OCT"></p>

<h1 align="center">OCT · Organic Chemistry Tutor</h1>

<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong></p>

2026 年英国化学奥赛（UKChO）有一道有机推断题，要求从产物 E 反推三种原料。题目给了反应通式，找准几个取代基的位置，就能把答案写出来。至于这三个分子是怎样一步步变成 E 的，题目没问，参考答案也没讲。

学有机化学，光知道这道题怎么做，往往还不够。很多反应看起来差得很远，真正发生的化学变化却有相通之处。弄懂了其中的机理，以后碰到陌生的反应，就有了推断的依据。

比如下面两道题，一道要反推原料，另一道要预测产物。两道题里都有一步是富电子的碳进攻醛的羰基碳。认出这两个碳，就知道两个分子会从哪里连起来。

即使不知道反应的名字，也可以把题目截图发给装有 OCT 的 AI 助手，让它用题里的分子画出机理，讲清楚参考答案省略的每一步。

## 从产物 E 反推三种原料

[第 2(g) 问](https://edu.rsc.org/download?ac=546364#page=4)用到了 Passerini 反应。羧酸、异腈和醛或酮反应，生成的产物中既有酯基，又有酰胺基。

<p align="center"><img src="docs/images/ukcho-2026-2g.png" width="780" alt="英国皇家化学会 UKChO 2026 原题节选，含 Passerini 反应通式及产物 E。"></p>

通式的产物中只有一个酰胺，E 中却有两个。要从 E 反推原料，得先认出哪一个是这次反应生成的。

在通式的产物中，同时连着 R³ 和 R⁴ 的碳与酰胺的羰基碳直接相连。再看 E，沿下方的乙酰氧基（–OCOCH₃）往上找到 CH。与这个 CH 直接相连的是**左侧酰胺的羰基碳**。右侧酰胺的羰基碳与这个 CH 之间还隔着一个碳和一个氮。

先断开这两个碳之间的键，再把乙酰基从氧上拆下来。把 CH 和氧之间的单键改成双键，就得到醛基 –CHO。左边的酰胺拆回异腈时，三元环仍然连在氮上。乙酰基则对应第三种原料乙酸。

<p align="center"><img src="docs/images/passerini-reactants.png" width="775" alt="从左到右为环丙基异腈、保留右侧酰胺与双环的醛、乙酸。"></p>

这就是[参考答案中的三种原料](https://edu.rsc.org/download?ac=546365#page=4)。如果只看原料和产物，很容易把醛基的 C=O 和新生成的酰胺中的 C=O 对应起来。把机理画出来，就能看清醛基中的碳和氧各自去了哪里。

### 异腈与醛的加成

醛的羰基中，氧比碳更容易吸引共用电子，因而羰基碳带部分正电。异腈的末端碳恰好有一对孤对电子，可以进攻这个碳。新的 C–C 键形成时，醛的羰基氧从乙酸得到一个质子，变成羟基。

<p align="center"><img src="docs/images/passerini-addition.png" width="515" alt="环丙基异腈的末端碳进攻醛的羰基碳，乙酸提供质子。"></p>

这时得到的中间体叫腈鎓离子。刚才参与成键的异腈碳与带正电的氮以三键相连。乙酸根的氧进攻这个碳，三键中的一对 π 电子移到氮上，氮就恢复了电中性。

<p align="center"><img src="docs/images/passerini-capture.png" width="492" alt="乙酸根进攻腈鎓离子，碳氮三键变成双键。"></p>

### 乙酰基从一个氧转移到另一个氧

下图的中间体已经包含了三种原料的碳骨架。接下来发生的是乙酰基的转移。此时乙酰基连在左边的氧上，而在 E 中，它连在原先属于醛基的那个氧上。

右侧的羟基氧进攻乙酰基的羰基碳，形成五元环。下方的另一分子乙酸从羟基上接受一个质子，同时把一个质子转移给乙酰基的羰基氧。

<p align="center"><img src="docs/images/passerini-cyclization.png" width="418" alt="羟基氧与乙酰基的羰基碳成键，另一分子乙酸参与质子转移。"></p>

关环后，乙酰基原来的羰基碳同时连着环上的两个氧。开环时，刚形成的 C–O 键保留下来，原来连着左侧氧的那根键断开。乙酰基就这样从左侧的氧转移到了右侧的氧。

<p align="center"><img src="docs/images/passerini-opening.png" width="539" alt="五元环开环，乙酰基的羰基恢复，左侧氧形成酰胺羰基，氮得到质子。"></p>

断键时留下的那对电子形成了酰胺羰基的 π 键。与此同时，C=N 变成 C–N，氮得到一个质子，协助转移质子的乙酸也重新生成。

<p align="center"><img src="docs/images/passerini-product.png" width="500" alt="完整产物 E 和再生的乙酸。右侧原有的酰胺、双环和题设的 R 均保留。"></p>

再看 E 左侧的酰胺。**羰基的碳来自异腈，氧来自乙酸。** 原来醛基中的碳变成了旁边的 CH，醛基中的氧还连在这个 CH 上，只是另一端接上了乙酰基。最初反推原料时断开的那根 C–C 键，正是异腈和醛在第一步形成的键。

## 从丁醛到支链烯醛

[UKChO 2020 第 3(e) 问](https://edu.rsc.org/download?ac=515424#page=6)要求先根据谱图数据确定原料 E，再画出两分子 E 缩合生成的产物 F。通式里画了两种羰基化合物，这道题里却是同一种醛分别起了两种作用。

<p align="center"><a href="docs/images/ukcho-2020-3e.png"><img src="docs/images/ukcho-2020-3e.svg" width="780" alt="UKChO 2020 第 3(e) 问高清重排。两分子 E 生成 F 和水，附分子式、红外和氢谱数据。点击查看原卷截图。"></a></p>

E 的分子式是 C₄H₈O。9.7 ppm 处的信号对应一个醛氢，裂分为三重峰，说明醛基旁边是 CH₂。0.9 ppm 处的三重峰对应三个氢，说明另一端有 CH₃CH₂–。两段连起来，得到的就是**丁醛 CH₃CH₂CH₂CHO**。

上一题中，进攻醛基的是异腈。这里只有丁醛和碱。把其中一分子丁醛的醛基碳记作 1 号，旁边的 2 号碳也叫 α 碳。OH⁻ 从 2 号碳上夺取一个质子，生成烯醇负离子。负电荷可以在 2 号碳和氧之间离域。

<p align="center"><img src="docs/images/aldol-enolate.png" width="583" alt="丁醛的 α 氢被氢氧根夺取，生成烯醇负离子和水。"></p>

下图把烯醇负离子画在上方，另一分子丁醛画在下方。虽然负号标在氧上，2 号碳也能参与反应。当氧上的孤对电子重新形成 C=O 时，C=C 的 π 电子就能用来形成新的碳碳键。右图中间的竖线连接的正是上方的 2 号碳和下方的醛基碳。

<p align="center"><img src="docs/images/aldol-addition.png" width="667" alt="第一分子的 2 号碳与第二分子的醛基碳成键，后者的羰基氧带负电。"></p>

第二分子丁醛的羰基氧得到一对电子，带上负电荷，再从水中接受一个质子，形成羟基。第一分子的醛基则保留了下来。这样就得到了 β-羟基醛。

<p align="center"><img src="docs/images/aldol-protonation.png" width="800" alt="醇盐从水中得到质子，生成 β-羟基醛和氢氧根。"></p>

羟醛加成的产物是 C₈H₁₆O₂，比题目中的 F 多了两个氢和一个氧。反应还要继续，净脱去一分子水。2 号碳上还剩一个氢，OH⁻ 可以再次从这里夺取质子。

<p align="center"><img src="docs/images/aldol-deprotonation.png" width="690" alt="氢氧根夺取 2 号碳上剩下的氢，生成第二个烯醇负离子。"></p>

这次形成的烯醇负离子在恢复 C=O 的同时消去 OH⁻。刚才连接两分子丁醛的单键变成了双键，与醛基共轭。

<p align="center"><img src="docs/images/aldol-elimination.png" width="757" alt="消去氢氧根后得到共轭烯醛。两分子丁醛之间的新键变成双键。"></p>

从右上方的醛基碳开始，沿双键向下，再往右数到链端，主链共有六个碳。第一分子丁醛的 3 号和 4 号碳组成了连在 2 号碳上的乙基支链。因此 [F 是 2-乙基己-2-烯醛](https://edu.rsc.org/download?ac=515426#page=6)。它的共轭双键和羰基也与题中 1628 和 1687 cm⁻¹ 两个红外吸收峰相符。

## 使用 OCT

[Skill](skills/oct/SKILL.md) 负责组织讲解，[MCP 工具](skills/oct/references/drawing.md)负责绘制结构和弯箭头，检查电子转移与键级、电荷的变化是否相符。可以只看某一步，也可以把整段讲解保存成离线网页。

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

保留这个目录。在新对话里附上题图，输入 `$oct`，再写明想了解的步骤。

其他支持 Skill 和 MCP 的助手可以加载[整个 Skill 目录](skills/oct)，再把 `.venv/bin/oct-tutor` 的绝对路径注册为 stdio 服务。Windows 下使用 `.venv\Scripts\oct-tutor.exe`。

## 题图与许可

题图来自英国皇家化学会发布的 UKChO 试卷。[2026 年试题](https://edu.rsc.org/download?ac=546364#page=15)直接截自原卷。[2020 年试题](https://edu.rsc.org/download?ac=515424#page=14)中的反应式和谱学数据经过重新排版，点击题图可查看原截图。题图及其改编部分沿用 CC BY-NC-SA 许可，作者名单见原卷。

本文的机理图用 ChemDraw 单独排版绘制。OCT 默认使用 RDKit 预览，自动排版与文中插图会有差异。

[代码采用 MIT 许可证](LICENSE) · [机理测试](tests/test_ukcho.py)
