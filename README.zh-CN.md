<p align="center"><img src="skills/oct/assets/oct.png" width="138" alt="OCT"></p>

<h1 align="center">Organic Chemistry Tutor</h1>

<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong></p>

有机化学题里，反应物和产物之间往往只画了一根箭头。把题目发给装有 OCT 的 AI 助手，就可以接着问这一步是怎么发生的。

下面两道题来自英国化学奥赛（UKChO）。反应式是题目给的，后面的追问和机理是我们补的。

## 丁二烯和乙烯怎样成环？

[UKChO 2022 第 3 题](https://edu.rsc.org/download?ac=518812#page=6)用下面的反应介绍狄尔斯–阿尔德反应。第 (d) 问要求照这个例子，画出另外两个反应的产物 W 和 X。

<p align="center"><img src="docs/images/diels-alder.png" width="430" alt="题给示例，1,3-丁二烯和乙烯生成环己烯"></p>

> 反应前有三个双键，成环后只剩一个。为什么它偏偏出现在原来是单键的地方？

丁二烯的两个末端都是 CH₂。成环时，它们各和乙烯的一个碳形成一根新的 C–C 单键。这时每个末端碳都连着两个氢和两个碳，已经是四价了。

<p align="center"><img src="docs/images/diels-alder-arrows.png" width="370" alt="三根弯箭头表示同一步协同反应。丁二烯两端分别与乙烯成键，内侧两个碳之间形成双键。"></p>

原来的三个双键各提供一对 π 电子。其中两对形成这两根新单键，另一对在丁二烯中间的两个碳之间形成 π 键，原来的单键就变成了双键。图里的三根弯箭头表示[同一步协同反应](https://openstax.org/books/organic-chemistry/pages/14-4-the-diels-alder-cycloaddition-reaction)。

## 烯醇 B 怎样变成碘代酮 C？

[UKChO 2025 第 6 题](https://edu.rsc.org/download?ac=539831#page=11)给出酮的碘代反应，要求写出碘浓度很高时生成 C 的速率方程。下面是题图中的第 3 步。

<p align="center"><img src="docs/images/iodination.png" width="630" alt="题图第 3 步，烯醇 B 与碘反应生成 α-碘代酮 C 和 HI"></p>

> 我以为双键两端会各加一个碘。为什么这里只有一个碘，羟基还变回了羰基？

B 的羟基直接连在双键上。氧上的孤对电子可以与 C=C [共轭](https://openstax.org/books/organic-chemistry/pages/22-2-reactivity-of-enols-a-substitution-reactions)，使双键末端的 CH₂ 电子云密度较高。这个碳与 I₂ 中的一个碘原子成键，另一个碘原子带着 I–I 键的电子对离去，成为 I⁻。

<p align="center"><img src="docs/images/iodination-arrows.png" width="702" alt="末端碳与碘成键，I–I 键断裂，氧上的孤对电子形成 C=O，得到质子化的酮和碘离子。"></p>

同时，氧提供一对电子，形成 C=O 的 π 键。**这时氧上还连着氢**，所以氧带正电荷。氧失去这个质子后就得到中性的酮 C。题图把脱去的质子和 I⁻ 合写成了 HI。

## 怎么用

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

保留这个目录，打开新对话，附上题图并输入 `$oct 从 B 到 C，碘为什么接在这个碳上？`

其他支持 Skill 和 MCP 的助手可以加载[整个 Skill 目录](skills/oct)，再把 `.venv/bin/oct-tutor` 的绝对路径注册为 stdio 服务。Windows 下使用 `.venv\Scripts\oct-tutor.exe`。

<details>
<summary>图的来源与测试方法</summary>

上面的图根据英国皇家化学会的试卷用 ChemDraw 重新绘制。开源版默认使用 RDKit 预览，无需安装 ChemDraw。

[这两道题的测试](tests/test_ukcho.py)固定每一步的起点和终点，再逐根删去或反转弯箭头。两幅图共有 6 根弯箭头，12 种错误都能检出。这个检查能发现电子去向和给定结构之间的矛盾，不能单独证明反应实际经过哪条路径。

在仓库根目录运行 `.venv/bin/python -m unittest discover -s tests` 即可复现。

</details>

[MIT 许可证](LICENSE)
