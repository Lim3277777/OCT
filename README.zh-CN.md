<p align="center"><img src="skills/oct/assets/oct.png" width="138" alt="Organic Chemistry Tutor"></p>

# Organic Chemistry Tutor

[English](README.md) · **简体中文**

> 前面几步我都看懂了。从 I 到 V，为什么离去的是甲醇？

![中间体 I 生成 V 和甲醇时，两对电子怎样移动。](docs/images/methanol-zh.png)

把反应式、题目截图，或自己画到一半的机理发给 AI，指出卡在哪一步就行。**Organic Chemistry Tutor** 的 [Skill](skills/oct/SKILL.md) 负责引导 AI 讲解，MCP 负责画结构、标弯箭头，核对电子去向。

想自己推下去，可以只要一个提示。已经画完了，也可以只问「我这根箭头画反了吗？」原子编号交给 AI 处理。需要留作笔记时，可以要一张图、一份能在 ChemDraw 里编辑的结构，或一个离线打开的讲解页面。

## 再看两道国际化学奥赛题

![醇盐进攻末端碳，邻位手性中心的构型保持不变。](docs/images/epoxide-zh.png)

![氯离子进攻一级碳，原来醇中的氧成为羰基氧。](docs/images/chloride-zh.png)

题目来自 [IChO 2022 第 9.3、9.4 问](https://www.icho2022.cn/_upload/article/files/d9/f2/1e995bec459daf15ce1ba02e731b/c8e467d7-7049-40c3-825c-86cd4cedb001.pdf#page=73) 和 [IChO 2021 第 7 题 B.1](https://www.icho2021.org/problems/theoretical/theoretical_problem.pdf#page=63)。[2022 年评分标准](https://www.icho2022.cn/_upload/article/files/d9/f2/1e995bec459daf15ce1ba02e731b/c8e467d7-7049-40c3-825c-86cd4cedb001.pdf#page=108) 给出了结构和中间体的先后顺序。图中的弯箭头是我们根据这些信息补画的机理。

示例中的共同骨架和箭头位置经过手动调整，再通过本机 MCP 调用 ChemDraw 出图。开源版默认用 RDKit 预览。

## 在 Codex 里使用

装好 [uv](https://docs.astral.sh/uv/) 和 [Codex CLI](https://developers.openai.com/codex/cli/) 后，在 macOS 或 Linux 上运行以下命令。

```sh
git clone https://github.com/Lim3277777/OCT.git
cd OCT
uv venv --python 3.11
uv pip install .
codex mcp add oct -- "$PWD/.venv/bin/oct-tutor"
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/oct" "$HOME/.agents/skills/oct"
```

保留安装目录，开一个新对话，附上反应式，试试 `$oct 这一步为什么会成环？把两根弯箭头画出来。`

使用其他 AI 助手时，安装完整的 [Skill 目录](skills/oct)，把 `.venv/bin/oct-tutor` 的绝对路径注册为 stdio MCP 服务。Windows 下用 `.venv\Scripts\oct-tutor.exe`。具体用法见[工具示例](skills/oct/references/drawing.md)。

## 少画一根箭头，能检查出来吗？

我们从 2022 年第 9 题中选了五步，固定反应物和产物，每次只改动一根箭头。

| 输入 | 核对结果 |
| --- | ---: |
| 原来的箭头 | 5/5 通过 |
| 只交换两根箭头的输入顺序 | 5/5 通过 |
| 漏画一根 | 10/10 检出 |
| 一根箭头方向画反 | 10/10 检出 |
| 成键电子对归给了错误的原子 | 5/5 检出 |

这项测试核对的是电子去向能否解释给定的键和电荷变化。运行 `.venv/bin/python -m unittest discover -s tests` 可以复现[这组测试](tests/test_icho.py)。

[MIT 许可证](LICENSE)
