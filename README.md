<p align="center"><img src="skills/oct/assets/oct.png" width="138" alt="OCT"></p>

<h1 align="center">Organic Chemistry Tutor</h1>

<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

A reaction scheme can fit several steps into a single arrow. Give an AI assistant a problem or a photo of your work and ask how one structure turns into the next. Organic Chemistry Tutor (OCT) helps the assistant draw the missing steps and explain them.

These two UK Chemistry Olympiad problems give you the reaction. Here’s what you might ask next.

## How do butadiene and ethene form a ring?

[UKChO 2022, Question 3](https://edu.rsc.org/download?ac=518812#page=6) introduces the Diels–Alder reaction with this example. Part (d) asks you to predict the products W and X of two other reactions.

<p align="center"><img src="docs/images/diels-alder.png" width="430" alt="The example in the question. 1,3-Butadiene and ethene form cyclohexene."></p>

> I started with three double bonds. Why is there only one in the ring, and why is it where I used to have a single bond?

Each end of butadiene is a CH₂ group. When the ring closes, each of those carbons forms a bond to one carbon of ethene. That gives each end carbon four single bonds, two to hydrogen and two to carbon.

<p align="center"><img src="docs/images/diels-alder-arrows.png" width="370" alt="Three simultaneous curved arrows show two bonds forming to ethene and a new π bond forming between the inner carbons of the diene."></p>

The three original π bonds supplied six electrons. Four go into the two new single bonds. The other two form a π bond between the inner carbons of butadiene. That's why the double bond in the ring is new. All three arrows describe [one concerted step](https://openstax.org/books/organic-chemistry/pages/14-4-the-diels-alder-cycloaddition-reaction).

## How does enol B become ketone C?

[UKChO 2025, Question 6](https://edu.rsc.org/download?ac=539831#page=11) asks for the rate law for the formation of C at high iodine concentrations. This is step 3 of the scheme in the paper.

<p align="center"><img src="docs/images/iodination.png" width="630" alt="Step 3 in the question. Enol B reacts with iodine to form the α-iodoketone C and HI."></p>

> I expected one iodine on each carbon of the double bond. Why does only one iodine stay, and how does the C=O come back?

In B, the OH group is attached directly to the double bond. A lone pair on oxygen can [donate into the π system](https://openstax.org/books/organic-chemistry/pages/22-2-reactivity-of-enols-a-substitution-reactions), making the terminal CH₂ carbon especially electron rich. That carbon bonds to one iodine atom. The other takes both electrons from the I–I bond and leaves as I⁻.

<p align="center"><img src="docs/images/iodination-arrows.png" width="702" alt="The terminal carbon bonds to iodine as the I–I bond breaks and an oxygen lone pair forms the carbonyl π bond. The products here are a protonated ketone and iodide."></p>

As the C–I bond forms, a lone pair on oxygen forms the C=O π bond. **The hydrogen is still attached to oxygen**, so oxygen now carries a positive charge. Losing that proton gives neutral ketone C. The overall equation accounts for the proton and the departing iodide as HI.

## Using OCT

Attach a reaction scheme or a photo of your work. You can ask for a worked solution or point to one step.

- “Just a hint. Where should my first arrow start?”
- “I ended up with an extra positive charge. Which step went wrong?”
- “Why do we add acid first? Show me the intermediate.”

The [Skill](skills/oct/SKILL.md) guides the explanation. The [MCP tools](skills/oct/references/drawing.md) draw structures and check whether the arrows account for the changes in bonds and charges. You can also save the diagrams and explanation together as an offline web page.

### Install in Codex

Install [uv](https://docs.astral.sh/uv/) and the [Codex CLI](https://developers.openai.com/codex/cli/), then run these commands on macOS or Linux.

```sh
git clone https://github.com/Lim3277777/OCT.git
cd OCT
uv venv --python 3.11
uv pip install .
codex mcp add oct -- "$PWD/.venv/bin/oct-tutor"
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/oct" "$HOME/.agents/skills/oct"
```

Keep the checkout in place. Start a new conversation, attach the problem and try `$oct In B → C, why does iodine bond to this carbon?`

For another agent that supports skills and MCP, install the [skill directory](skills/oct) and register the absolute path to `.venv/bin/oct-tutor` as a stdio server. On Windows, use `.venv\Scripts\oct-tutor.exe`.

<details>
<summary>About the figures and tests</summary>

The reaction schemes are redrawn from Royal Society of Chemistry papers. We added the student questions and proposed mechanisms. The figures above were laid out and rendered in ChemDraw. The open-source package uses RDKit for previews by default and runs without ChemDraw.

[The example tests](tests/test_ukcho.py) hold the starting and ending structures fixed, then remove or reverse one curved arrow at a time. Across the six arrows in these two examples, the checker flags all 12 changes. This tests electron accounting. Establishing which pathway a reaction follows requires chemical evidence.

Run `.venv/bin/python -m unittest discover -s tests` from the repository root to repeat the tests.

</details>

[MIT license](LICENSE)
