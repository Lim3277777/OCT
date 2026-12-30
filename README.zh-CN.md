<p align="center"><img src="skills/oct/assets/oct.png" width="138" alt="OCT"></p>

<h1 align="center">Organic Chemistry Tutor</h1>

<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong></p>

有机化学题里，反应物和产物之间往往只画了一根箭头。把题目发给装有 OCT 的 AI 助手，就可以接着问这一步是怎么发生的。

下面两道题来自英国化学奥赛（UKChO）。题目给出了反应式，追问和机理由我们补充。

## 酰胺里的羰基碳从哪儿来？

[UKChO 2026 第 2(h) 问](https://edu.rsc.org/download?ac=546364#page=4)给出了 Passerini 反应的通式和一组试剂，问一共能得到多少种产物。我们从中选出正丙基异腈、环戊酮和乙酸，把异腈末端的碳标成 ¹³C，方便追踪。

<p align="center"><img src="docs/images/passerini.png" width="796" alt="正丙基异腈、环戊酮与乙酸生成含酯基和酰胺基的产物。¹³C 是为讲解添加的标记。"></p>

> 我以为酰胺里的 C=O 来自环戊酮。异腈里的碳原来只连着氮，怎么会变成羰基碳？氧又是从哪儿来的？

环戊酮原来的羰基碳还在五元环上，产物里酰胺的羰基碳却在环外。它来自**异腈的末端碳**，与它形成双键的氧来自**乙酸**。

<p align="center"><img src="docs/images/passerini-addition.png" width="818" alt="左图中异腈碳和环戊酮成键。右图中乙酸根的氧进攻同一个标记碳，碳氮三键的一对电子移向氮。"></p>

1. ¹³C 用孤对电子进攻环戊酮的羰基碳，形成新的 C–C 键。原来的羰基氧接受乙酸提供的质子，变成环上的羟基。
2. 现在 ¹³C 是腈鎓离子中 C≡N⁺ 的碳。这一段还可以写成 ¹³C⁺=N 的共振式，说明为什么乙酸根会进攻这个碳。随着 C–O 键形成，C≡N 的一对 π 电子移到氮上。

<p align="center"><img src="docs/images/passerini-rearrangement.png" width="760" alt="左侧中间体的乙酰基从连接 ¹³C 的氧转移到环上的羟基氧。原来连接 ¹³C 的氧留在原处，形成酰胺羰基。"></p>

最后移动的是**乙酰基**（CH₃CO–）。它从左图中连着 ¹³C 的氧转移到环上的羟基氧。原来连着 ¹³C 的氧留了下来，形成 ¹³C=O，氮则得到一个质子。这就解释了为什么产物里同时有酯和酰胺。

这里采用文献提出的[经腈鎓离子的路径](https://pubmed.ncbi.nlm.nih.gov/25974627/)。图中省略了协助质子转移的酸分子，最后一幅画的是[重排](https://pmc.ncbi.nlm.nih.gov/articles/PMC10107905/)前后的结构。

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

上面的例子取材于英国皇家化学会的试卷，结构和机理用 ChemDraw 绘制。开源版默认使用 RDKit 预览，无需安装 ChemDraw。

[这两道题的测试](tests/test_ukcho.py)固定每一步的起点和终点，再逐根删去或反转弯箭头。两个例子共有 8 根弯箭头，16 种错误都能检出。这个检查能发现电子去向和给定结构之间的矛盾，不能单独证明反应实际经过哪条路径。

在仓库根目录运行 `.venv/bin/python -m unittest discover -s tests` 即可复现。

</details>

[MIT 许可证](LICENSE)
