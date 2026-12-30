<p align="center"><img src="skills/oct/assets/oct.png" width="138" alt="OCT"></p>

<h1 align="center">OCT · Organic Chemistry Tutor</h1>

<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

What do you search for when a problem gives you a reaction but never names it?

Send a screenshot to an AI assistant with OCT installed. Ask, “How did those two carbons end up next to each other? Can you draw the mechanism?” In these two UK Chemistry Olympiad problems, following one new bond tells you how to tackle the next part.

## Two amides in E. Which one did we just make?

[UKChO 2026, Question 2(g)](https://edu.rsc.org/download?ac=546364#page=4) gives the general Passerini reaction and asks you to work backward from E to three starting materials. Look at where the amide sits in the general scheme, then look at E.

<p align="center"><img src="docs/images/ukcho-2026-2g.png" width="780" alt="Royal Society of Chemistry, UKChO 2026. The general Passerini reaction and compound E, followed by the question asking for three starting materials."></p>

> The amide in the scheme is on the right. E has an amide on the right, too. Why does the answer leave that whole side intact? Can you draw the mechanism?

Find the CH in E with an acetate group (–OCOCH₃) pointing down. **The amide carbonyl directly bonded to that CH is on the left.** A carbon and a nitrogen separate the other amide carbonyl from the same CH.

Why does it matter that those two carbons are neighbors? Let R′ stand for everything to the right of that CH, including the other amide and the fused rings. Now we can see how the three pieces fit together.

<p align="center"><img src="docs/images/passerini-addition.png" width="750" alt="The terminal carbon of cyclopropyl isocyanide attacks the aldehyde. Acetate then attacks the nitrilium carbon as a pair of electrons moves to nitrogen."></p>

1. The terminal carbon of the isocyanide uses its lone pair to attack the carbonyl carbon of the aldehyde. **This forms the bond between the two carbons.** The aldehyde oxygen picks up a proton from acetic acid to give an OH group.
2. The former isocyanide carbon is now triple-bonded to a positively charged nitrogen. An oxygen of acetate attacks that carbon as one π electron pair moves from the triple bond onto nitrogen.

<p align="center"><img src="docs/images/passerini-rearrangement.png" width="650" alt="The acetyl group moves from the upper oxygen to the lower OH. The upper oxygen becomes the amide carbonyl oxygen."></p>

Follow the acetyl group (CH₃CO–) at the top left. It moves from the upper oxygen to the OH below. The upper oxygen stays on its original carbon and forms a C=O as nitrogen gains a proton. **The isocyanide carbon is now the amide carbonyl carbon. The aldehyde carbon is the CH bearing the acetate group.** The bond between them has stayed intact.

> So which two bonds should I cut in E?

Disconnect the C–C bond we just traced. Then cut the O–C(=O)CH₃ bond, keeping the oxygen on the CH. Restoring the C=O there gives an aldehyde because that carbon bears a hydrogen. On the left, restore the triple bond between the amide nitrogen and carbonyl carbon (–N⁺≡C⁻) to recover cyclopropyl isocyanide. The acetyl group comes from acetic acid. Expand R′ and you have all three starting materials.

<p align="center"><img src="docs/images/passerini-reactants.png" width="775" alt="Cyclopropyl isocyanide, an aldehyde retaining the other amide and the fused rings, and acetic acid."></p>

Compare the [mark scheme](https://edu.rsc.org/download?ac=546365#page=4). The three-membered ring is bonded directly to nitrogen. Drawing cyclopropyl–C≡N would give a nitrile.

<details>
<summary>Does the exam give this mechanism?</summary>

The paper gives the general reaction and the mark scheme shows the starting materials. Our arrows follow a [proposed nitrilium pathway](https://pubmed.ncbi.nlm.nih.gov/25974627/). We omit additional acid molecules that assist proton transfer. The second mechanism diagram shows the structures before and after the [rearrangement](https://pmc.ncbi.nlm.nih.gov/articles/PMC10107905/).

</details>

## Two four-carbon aldehydes. Why a six-carbon parent chain?

[UKChO 2020, Question 3(e)](https://edu.rsc.org/download?ac=515424#page=6) gives a general condensation scheme and some spectra. The letter E now refers to a different compound.

<p align="center"><img src="docs/images/ukcho-2020-3e.png" width="780" alt="Royal Society of Chemistry, UKChO 2020. Two molecules of E form F and water in the presence of NaOH. The paper gives molecular formulas, IR and NMR data."></p>

E has the formula C₄H₈O. The aldehyde proton at 9.7 ppm gives a triplet, so the adjacent carbon carries two hydrogens. The three-proton triplet at 0.9 ppm puts a CH₃CH₂– group at the other end. That gives butanal, CH₃CH₂CH₂CHO.

> I got butanal, but I joined the two chains end to end and drew eight carbons in a row. Which carbons actually join up?

Number the aldehyde carbon of the upper molecule C1. Hydroxide removes a proton from **C2**, the carbon next to it, to form an enolate. All three curved arrows below belong to the same step.

<p align="center"><img src="docs/images/aldol-addition.png" width="620" alt="The alpha carbon of the upper enolate bonds to the carbonyl carbon of the lower butanal. The new bond is vertical in the structure on the right."></p>

The vertical line in the middle of the product is the new bond. It joins **C2 of the upper molecule** to **the aldehyde carbon of the lower one**. The lower oxygen now carries a negative charge. It takes a proton from water to give the alcohol shown below. This is an [aldol addition](https://openstax.org/books/organic-chemistry/pages/23-1-carbonyl-condensations-the-aldol-reaction).

<p align="center"><img src="docs/images/aldol-loss.png" width="675" alt="Dehydration turns the vertical single bond into a double bond. The aldehyde at the upper right remains intact."></p>

Base removes the remaining proton from C2. The resulting enolate expels hydroxide, turning that vertical line into a double bond. Overall, the molecule [loses water](https://openstax.org/books/organic-chemistry/pages/23-3-dehydration-of-aldol-products-synthesis-of-enones).

Start at the aldehyde in the upper right, count down through the double bond and follow the chain to the right. That gives six carbons. The two carbons at the upper left are still attached to C2 as an ethyl branch. All eight are present in F, **2-ethylhex-2-enal**. The [mark scheme](https://edu.rsc.org/download?ac=515426#page=6) accepts either alkene geometry.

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

Keep the checkout in place. Start a new conversation, attach the problem and try `$oct Draw the mechanism and show me where to disconnect E.`

For another agent that supports skills and MCP, install the [skill directory](skills/oct) and register the absolute path to `.venv/bin/oct-tutor` as a stdio server. On Windows, use `.venv\Scripts\oct-tutor.exe`.

<details>
<summary>About the figures and tests</summary>

The two exam excerpts are cropped from the Royal Society of Chemistry’s UK Chemistry Olympiad papers. The excerpts and their adaptations retain the papers’ CC BY-NC-SA terms. See the author credits and licenses for [2026, p. 15](https://edu.rsc.org/download?ac=546364#page=15) and [2020, p. 14](https://edu.rsc.org/download?ac=515424#page=14).

The student questions are illustrative. We laid out the mechanism and answer figures separately in ChemDraw. OCT runs without ChemDraw and uses RDKit for previews by default. Automatic layouts will differ from these illustrations.

[The example tests](tests/test_ukcho.py) use methyl for the spectator group R′ in the first problem. They hold the starting and ending structures fixed for each set of arrows, then remove or reverse one curved arrow at a time. Across the eight arrows in these two examples, the checker flags all 16 changes. This tests electron accounting. Establishing which pathway a reaction follows requires chemical evidence.

Run `.venv/bin/python -m unittest discover -s tests` from the repository root to repeat the tests.

</details>

[Code license (MIT)](LICENSE)
