<p align="center"><img src="skills/oct/assets/oct.png" width="138" alt="OCT"></p>

<h1 align="center">OCT · Organic Chemistry Tutor</h1>

<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong></p>

做 UKChO 的有机推断题，有时只要把几个取代基一一对应，就能写出正确答案。可要把反应机理从头画到尾，光靠通式就不够了。

拿 2026 年的一道题来说。题目给出产物 E，让我们倒推三种原料。参考答案给出了三种原料的结构，却没画出它们怎样一步步变成 E。

复习时，花点时间弄懂这几步很值得。下次换个底物，或是把产物换个方向画，仍然能认出反应发生在哪里。\n\n把题图发给装有 OCT 的 AI 助手，就可以直接用题中的分子讲解机理，逐步画出哪些键断开、哪些键形成。遇到不熟悉的反应，也用不着先查出它的名字。

## 从产物 E 反推三种原料

[UKChO 2026 第 2(g) 问](https://edu.rsc.org/download?ac=546364#page=4)考的是 Passerini 反应。把羧酸、异腈和醛或酮放在一起反应，得到的产物同时含有酯基和酰胺基。

<p align="center"><img src="docs/images/ukcho-2026-2g.png" width="780" alt="英国皇家化学会 UKChO 2026 原题节选，含 Passerini 反应通式及产物 E。"></p>

通式里，酰胺画在右边。E 的右边恰好也有一个酰胺，很容易把它们当成同一部分。其实 E 中新生成的酰胺在**左边**。

判断的依据就在 E 下方的乙酰氧基（–OCOCH₃）。沿着它往上，找到与氧相连的那个 CH。这个 CH 和左侧酰胺的羰基碳直接相连，右侧的酰胺则隔得更远。通式里也能找到这两个相邻的碳，只是左右颠倒了。

沿这两个碳之间的键拆开 E，再断开酯基中乙酰基和氧之间的键。氧留在 CH 上，恢复 C=O 后就得到醛。左侧酰胺里的氮和羰基碳来自同一个异腈，三元环一直连在氮上。剩下的乙酰基来自乙酸。

<p align="center"><img src="docs/images/passerini-reactants.png" width="775" alt="从左到右为环丙基异腈、保留右侧酰胺与双环的醛、乙酸。"></p>

到这里，[这道题的三种原料](https://edu.rsc.org/download?ac=546365#page=4)就找齐了。接着把反应正着画一遍。值得留意的是，原料里明明有一个醛基，产物中新生成的酰胺羰基却连碳带氧都另有来源。

### 异腈和醛先形成一根碳碳键

异腈的末端碳有一对孤对电子。醛的羰基氧吸引成键电子，使羰基碳带部分正电。异腈的碳进攻这个羰基碳，两个原本分属不同分子的碳就连在了一起。同时，醛的氧从乙酸得到一个质子，形成羟基。

<p align="center"><img src="docs/images/passerini-addition.png" width="515" alt="环丙基异腈的末端碳进攻醛的羰基碳，乙酸提供质子。"></p>

新键的左端现在是腈鎓离子中与氮形成三键的碳。乙酸根的氧进攻这个碳，碳氮三键中的一对 π 电子移到氮上，氮的正电荷随之消失。

<p align="center"><img src="docs/images/passerini-capture.png" width="492" alt="乙酸根进攻腈鎓离子，碳氮三键变成双键。"></p>

### 乙酰基从一个氧转移到另一个氧

画到这里，三个分子已经连成了一个。下图中，乙酰基还连在左边的氧上，而 E 中的乙酰基连在右边原来属于醛的氧上。

右边的羟基氧进攻乙酰基的羰基碳，分子内形成一个五元环。图下方的另一分子乙酸协助转移质子。它接受羟基上的质子，同时把自己的质子交给乙酰基的羰基氧。

<p align="center"><img src="docs/images/passerini-cyclization.png" width="418" alt="羟基氧与乙酰基的羰基碳成键，另一分子乙酸参与质子转移。"></p>

在下图的五元环里，乙酰基原来的羰基碳同时连着环上的两个氧。这正是乙酰基能换位置的原因。开环时，它和左边那个氧之间的键断开，和右边那个氧之间的键保留下来。

<p align="center"><img src="docs/images/passerini-opening.png" width="539" alt="五元环开环，乙酰基的羰基恢复，左侧氧形成酰胺羰基，氮得到质子。"></p>

断键的那对电子用来形成左侧的 C=O。这个羰基的碳来自异腈，氧来自乙酸。与此同时，碳氮双键变成单键，氮得到一个质子。参与传递质子的乙酸也重新生成。把产物按原题的方向画出来，就得到了 E。

<p align="center"><img src="docs/images/passerini-product.png" width="500" alt="完整产物 E 和再生的乙酸。右侧原有的酰胺、双环和题设的 R 均保留。"></p>

第一步形成的 C–C 键在关环和开环时都保留了。这就解释了最初的判断。无论产物怎么画，**带乙酰氧基的碳和新生成的酰胺羰基碳一定相邻**。

## 两分子丁醛缩合后，主链有六个碳

[UKChO 2020 第 3(e) 问](https://edu.rsc.org/download?ac=515424#page=6)要求先读谱确定原料 E，再画出缩合产物 F。题目给了通式，却没提反应的名字。

<p align="center"><a href="docs/images/ukcho-2020-3e.png"><img src="docs/images/ukcho-2020-3e.svg" width="780" alt="UKChO 2020 第 3(e) 问高清重排。两分子 E 生成 F 和水，附分子式、红外和氢谱数据。点击查看原卷截图。"></a></p>

E 的分子式是 C₄H₈O。9.7 ppm 处的一个氢是醛氢，三重峰说明相邻的碳上有两个氢。0.9 ppm 处的三氢三重峰又给出了另一端的 CH₃CH₂–。两段接起来，**E 就是丁醛**。

把醛基碳记作 1 号，旁边的碳是 2 号，也叫 α 碳。OH⁻ 从 2 号碳上夺取一个质子。留下的电子可以和羰基的 π 电子一起离域，形成烯醇负离子。

<p align="center"><img src="docs/images/aldol-enolate.png" width="583" alt="丁醛的 α 氢被氢氧根夺取，生成烯醇负离子和水。"></p>

另一分子丁醛保留着原来的羰基。上方烯醇负离子的 2 号碳进攻下方丁醛的醛基碳，形成右图中间那根竖直的单键。

<p align="center"><img src="docs/images/aldol-addition.png" width="667" alt="第一分子的 2 号碳与第二分子的醛基碳成键，后者的羰基氧带负电。"></p>

第二分子原来的羰基氧从水中得到一个质子，变成羟基。产物里既有羟基，又保留了第一分子的醛基。到这里完成的是羟醛加成。

<p align="center"><img src="docs/images/aldol-protonation.png" width="800" alt="醇盐从水中得到质子，生成 β-羟基醛和氢氧根。"></p>

数一下原子，这时的分子式是 C₈H₁₆O₂。题目给的 F 是 C₈H₁₄O，正好少一分子水。要看清水是从哪里脱去的，可以再找一次 2 号碳。它上面还剩一个氢。

<p align="center"><img src="docs/images/aldol-deprotonation.png" width="690" alt="氢氧根夺取 2 号碳上剩下的氢，生成第二个烯醇负离子。"></p>

OH⁻ 夺取这个氢后，又得到一个烯醇负离子。接着，醛基的 C=O 恢复，旁边的羟基以 OH⁻ 离去。刚才形成的那根竖直单键变成了双键，与醛基共轭。

<p align="center"><img src="docs/images/aldol-elimination.png" width="757" alt="消去氢氧根后得到共轭烯醛。两分子丁醛之间的新键变成双键。"></p>

从右上方的醛基碳开始，沿双键向下，再往右数到链端，一共六个碳。第一分子原来的 3 号和 4 号碳留在左上方，成了 2 号碳上的乙基。所以 [F 是 2-乙基己-2-烯醛](https://edu.rsc.org/download?ac=515426#page=6)。题目中 1628 和 1687 cm⁻¹ 两个吸收峰也分别与共轭体系中的 C=C 和 C=O 相符。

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
