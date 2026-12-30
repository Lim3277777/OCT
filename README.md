<p align="center"><img src="skills/oct/assets/oct.png" width="138" alt="OCT"></p>

<h1 align="center">Organic Chemistry Tutor</h1>

<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

A reaction scheme can fit several steps into a single arrow. Give an AI assistant a problem or a photo of your work and ask how one structure turns into the next. Organic Chemistry Tutor (OCT) helps the assistant draw the missing steps and explain them.

Both UK Chemistry Olympiad problems below give you a reaction scheme. Here’s what you might ask next.

## Where does the amide carbonyl come from?

[UKChO 2026, Question 2(h)](https://edu.rsc.org/download?ac=546364#page=4) gives the general Passerini reaction and asks how many products a set of reagents could make. We picked one combination from the list and labeled the terminal carbon of propyl isocyanide with ¹³C to track it.

<p align="center"><img src="docs/images/passerini.png" width="796" alt="Propyl isocyanide, cyclopentanone and acetic acid form a product with an ester and an amide. The isotope label was added for this explanation."></p>

> I thought the amide C=O came from cyclopentanone. How does a carbon bonded only to nitrogen end up in a carbonyl? Where does the oxygen come from?

The original carbonyl carbon of cyclopentanone is still in the five-membered ring. The amide carbonyl lies outside it. Its carbon comes from **the isocyanide** and its oxygen comes from **acetic acid**.

<p align="center"><img src="docs/images/passerini-addition.png" width="818" alt="The labeled isocyanide carbon attacks the ketone. Acetate then attacks that same carbon as one pair from the triple bond moves to nitrogen."></p>

1. The labeled carbon uses its lone pair to form a C–C bond to the carbonyl carbon of cyclopentanone. The ketone oxygen takes a proton from acetic acid, giving the OH group on the ring.
2. The same carbon now belongs to a nitrilium ion. Drawing the ¹³C≡N⁺ group in its alternative resonance form, ¹³C⁺=N, shows why an oxygen of acetate attacks this carbon. As the C–O bond forms, one π electron pair from the C≡N bond moves onto nitrogen.

<p align="center"><img src="docs/images/passerini-rearrangement.png" width="760" alt="The acetyl group transfers to the OH on the ring. The oxygen attached to the labeled carbon stays there and forms the amide carbonyl."></p>

The group that moves next is **acetyl** (CH₃CO–). It transfers from the oxygen attached to ¹³C to the OH on the ring. The first oxygen stays on ¹³C and forms the carbonyl double bond as nitrogen gains a proton. This accounts for both the ester and the amide in the product.

This illustration follows a [proposed nitrilium pathway](https://pubmed.ncbi.nlm.nih.gov/25974627/). It omits acid molecules that assist proton transfer. The last figure shows the structures before and after the [rearrangement](https://pmc.ncbi.nlm.nih.gov/articles/PMC10107905/).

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

The examples are based on Royal Society of Chemistry papers. We added the student questions and proposed mechanisms. The figures above were laid out and rendered in ChemDraw. The open-source package uses RDKit for previews by default and runs without ChemDraw.

[The example tests](tests/test_ukcho.py) hold the starting and ending structures fixed, then remove or reverse one curved arrow at a time. Across the eight arrows in these two examples, the checker flags all 16 changes. This tests electron accounting. Establishing which pathway a reaction follows requires chemical evidence.

Run `.venv/bin/python -m unittest discover -s tests` from the repository root to repeat the tests.

</details>

[MIT license](LICENSE)
