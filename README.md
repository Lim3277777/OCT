<p align="center"><img src="skills/oct/assets/oct.png" width="138" alt="Organic Chemistry Tutor"></p>

# Organic Chemistry Tutor

**English** · [简体中文](README.zh-CN.md)

> I can follow the synthesis up to I. Why does methanol leave here?

![Two arrows show how intermediate I gives V and methanol.](docs/images/methanol-en.png)

Send your AI agent a reaction scheme, a photo of your work, or just the step that lost you. **Organic Chemistry Tutor** pairs a [Skill](skills/oct/SKILL.md) that guides the explanation with an MCP server that draws the structures and checks the electron flow.

Ask for the full mechanism, a hint, or a check of one arrow. The agent takes care of atom labels. You can also ask for an editable ChemDraw drawing, a PNG, or a page you can read offline.

## Two more questions from the IChO

![An alkoxide attacks the terminal carbon, leaving the neighboring stereocenter intact.](docs/images/epoxide-en.png)

![Chloride forms a new bond as the alcohol oxygen becomes a carbonyl oxygen.](docs/images/chloride-en.png)

The examples follow [IChO 2022, 9.3–9.4](https://www.icho2022.cn/_upload/article/files/d9/f2/1e995bec459daf15ce1ba02e731b/c8e467d7-7049-40c3-825c-86cd4cedb001.pdf#page=73) and [IChO 2021, 7 B.1](https://www.icho2021.org/problems/theoretical/theoretical_problem.pdf#page=63). The [2022 marking scheme](https://www.icho2022.cn/_upload/article/files/d9/f2/1e995bec459daf15ce1ba02e731b/c8e467d7-7049-40c3-825c-86cd4cedb001.pdf#page=108) gives the structures and their order. We added the curved arrows to explain the steps.

We aligned the shared structures and adjusted the arrow positions by hand for these examples, then rendered them in ChemDraw through a local MCP connection. The included preview uses RDKit.

## Install with Codex

With [uv](https://docs.astral.sh/uv/) and the [Codex CLI](https://developers.openai.com/codex/cli/) installed, run the following on macOS or Linux.

```sh
git clone https://github.com/Lim3277777/OCT.git
cd OCT
uv venv --python 3.11
uv pip install .
codex mcp add oct -- "$PWD/.venv/bin/oct-tutor"
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/oct" "$HOME/.agents/skills/oct"
```

Keep the folder in place. Start a new session, attach a reaction and ask `$oct Why does the ring close here? Show me both arrows.`

For another agent, install [the skill folder](skills/oct) and register the absolute path to `.venv/bin/oct-tutor` as a stdio MCP server. On Windows the executable is `.venv\Scripts\oct-tutor.exe`. See [tool examples](skills/oct/references/drawing.md).

## Can it spot a missing arrow?

We took five steps from IChO 2022 problem 9, kept the reactants and products fixed, and changed one arrow at a time.

| Input | Result |
| --- | ---: |
| Original arrows | 5/5 accepted |
| Same arrows listed in reverse order | 5/5 accepted |
| One arrow missing | 10/10 flagged |
| One arrow pointing backwards | 10/10 flagged |
| Bonding pair sent to the wrong atom | 5/5 flagged |

This checks whether the arrows account for the proposed changes in bonds and charges. To repeat [the test](tests/test_icho.py), run `.venv/bin/python -m unittest discover -s tests`.

[MIT license](LICENSE)
