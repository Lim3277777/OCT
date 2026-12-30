<p align="center"><img src="skills/oct/assets/oct.png" width="138" alt="OCT"></p>

<h1 align="center">OCT · Organic Chemistry Tutor</h1>

<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

In one problem from the 2026 UK Chemistry Olympiad, you can identify all three starting materials by matching the groups in product E to a general scheme. The mark scheme shows the three structures. It leaves out how those molecules come together.

It's worth working through those steps because the same chemistry turns up in unfamiliar reactions. The two problems below look quite different. One asks for starting materials and the other asks for a product. In both, an electron-rich carbon attacks the carbonyl carbon of an aldehyde. Once you recognize that step, you can predict where the two molecules join.

Send a screenshot to an AI assistant with OCT installed. It can draw the mechanism with the molecules from your problem and explain the steps the answer key leaves out. You can start with the picture even if you don't know the reaction's name.

## Working backward from compound E

[UKChO 2026, Question 2(g)](https://edu.rsc.org/download?ac=546364#page=4) introduces the Passerini reaction. A carboxylic acid, an isocyanide and an aldehyde or ketone give a product containing both an ester and an amide.

<p align="center"><img src="docs/images/ukcho-2026-2g.png" width="780" alt="Royal Society of Chemistry, UKChO 2026. The general Passerini reaction and compound E."></p>

The general scheme shows the amide on the right. E also has an amide on the right, but the one formed in this reaction is **on the left**.

Follow the acetate group (–OCOCH₃) at the bottom of E up to the CH bonded to its oxygen. That CH is directly attached to the carbonyl carbon of the left-hand amide. The same two carbons are neighbors in the general scheme, drawn the other way around.

Disconnect those two carbons and cut the bond between the acetyl group and the ester oxygen, leaving that oxygen on the CH. The CH bearing the acetate group has one hydrogen, so restoring its C=O gives an aldehyde. The nitrogen and carbonyl carbon of the left-hand amide came from an isocyanide. The three-membered ring stayed attached to nitrogen throughout. The acetyl group came from acetic acid.

<p align="center"><img src="docs/images/passerini-reactants.png" width="775" alt="Cyclopropyl isocyanide, the aldehyde with its original amide and fused rings, and acetic acid."></p>

Those are the [three structures the exam asks for](https://edu.rsc.org/download?ac=546365#page=4). Drawing the reaction forward reveals something harder to spot in the scheme. Although the aldehyde already has a C=O bond, neither atom of that bond ends up in the new amide carbonyl.

### Forming the new carbon–carbon bond

The terminal carbon of the isocyanide has a lone pair. In the aldehyde, oxygen draws electron density away from the carbonyl carbon, leaving it partially positive. The isocyanide carbon attacks that carbon. As the new C–C bond forms, the aldehyde oxygen takes a proton from acetic acid to give an OH group.

<p align="center"><img src="docs/images/passerini-addition.png" width="515" alt="Cyclopropyl isocyanide attacks the aldehyde as acetic acid donates a proton."></p>

The carbon at the left end of the new bond is now triple-bonded to a positively charged nitrogen. An oxygen of acetate attacks this carbon. One π pair from the triple bond moves onto nitrogen, neutralizing its charge.

<p align="center"><img src="docs/images/passerini-capture.png" width="492" alt="Acetate attacks the nitrilium carbon. The carbon–nitrogen triple bond becomes a double bond."></p>

### Moving the acetyl group from one oxygen to another

All three pieces are now joined. In the structure below, the acetyl group is still attached to the oxygen on the left. In E, it sits on the oxygen on the right, the one that came from the aldehyde.

The OH on the right attacks the acetyl carbonyl carbon, closing a five-membered ring. A second molecule of acetic acid, drawn underneath, takes a proton from the OH while donating its own proton to the acetyl carbonyl oxygen.

<p align="center"><img src="docs/images/passerini-cyclization.png" width="418" alt="The hydroxy oxygen bonds to the acetyl carbonyl carbon as a second acetic acid molecule transfers protons."></p>

In the five-membered ring, the former acetyl carbonyl carbon is bonded to **both** ring oxygens. That brief overlap makes the transfer possible. When the ring opens, the bond to the left oxygen breaks and the bond to the right oxygen stays intact.

<p align="center"><img src="docs/images/passerini-opening.png" width="539" alt="Ring opening restores the ester carbonyl and forms the amide carbonyl as nitrogen gains a proton."></p>

The electrons from the broken bond form the amide C=O. Its carbon came from the isocyanide and its oxygen came from acetic acid. Nitrogen gains a proton, and the second molecule of acetic acid is regenerated. Here is E in the orientation used in the paper.

<p align="center"><img src="docs/images/passerini-product.png" width="500" alt="E and the regenerated acetic acid. The original amide, fused rings and R substituent remain intact."></p>

The first bond we picked out in E connects the former aldehyde carbon to the former isocyanide carbon. They joined in the first step and stayed together through both ring closure and ring opening. **That bond tells us where to disconnect E**, whichever way the structure is drawn.

## Two molecules of butanal give a six-carbon parent chain

[UKChO 2020, Question 3(e)](https://edu.rsc.org/download?ac=515424#page=6) takes us in the other direction. We have to identify the starting material from spectra and then draw the condensation product. The paper shows the general reaction without naming it.

<p align="center"><a href="docs/images/ukcho-2020-3e.png"><img src="docs/images/ukcho-2020-3e.svg" width="780" alt="A typeset version of UKChO 2020, Question 3(e), showing the general condensation, formulas and spectral data. Select the figure for the original exam excerpt."></a></p>

The formula of E is C₄H₈O. The aldehyde proton at 9.7 ppm appears as a triplet, indicating two hydrogens on the neighboring carbon. A three-proton triplet at 0.9 ppm places CH₃CH₂– at the other end. Putting these pieces together gives **butanal**.

Number the aldehyde carbon C1. Its neighbor, C2, is the α carbon. Hydroxide removes a proton from C2. The resulting negative charge can spread over the α carbon and the carbonyl oxygen, giving an enolate.

<p align="center"><img src="docs/images/aldol-enolate.png" width="583" alt="Hydroxide removes an alpha proton from butanal to give the enolate and water."></p>

In the first problem, the isocyanide supplied the attacking carbon. Here the enolate plays that role. Although the drawing places the negative charge on oxygen, a lone pair on oxygen can re-form the carbonyl as the C=C π electrons form a new bond from C2 to the aldehyde carbon of a second butanal molecule. The new bond is the vertical line in the middle of the structure on the right.

<p align="center"><img src="docs/images/aldol-addition.png" width="667" alt="C2 of the first molecule forms a bond to the aldehyde carbon of the second. The second carbonyl oxygen gains a negative charge."></p>

The negatively charged oxygen takes a proton from water, giving an alcohol. The aldehyde of the first molecule is still present. This completes the aldol addition.

<p align="center"><img src="docs/images/aldol-protonation.png" width="800" alt="The alkoxide takes a proton from water to give a beta-hydroxy aldehyde and hydroxide."></p>

Counting atoms gives C₈H₁₆O₂. The formula given for F is C₈H₁₄O, exactly one water molecule short. To trace the loss of water, go back to C2. It still has one hydrogen.

<p align="center"><img src="docs/images/aldol-deprotonation.png" width="690" alt="Hydroxide removes the remaining proton on C2, forming a second enolate."></p>

Hydroxide removes that hydrogen to form another enolate. As the aldehyde C=O re-forms, the neighboring OH group leaves as hydroxide. The vertical single bond becomes a double bond conjugated with the carbonyl.

<p align="center"><img src="docs/images/aldol-elimination.png" width="757" alt="Elimination gives a conjugated aldehyde. The bond joining the two butanal molecules is now a double bond."></p>

Start at the aldehyde carbon in the upper right, count down through the double bond and follow the chain to the right. That gives six carbons. The original C3 and C4 of the first molecule sit at the upper left as an ethyl branch on C2. All eight carbons are present in [F, 2-ethylhex-2-enal](https://edu.rsc.org/download?ac=515426#page=6). The IR bands at 1628 and 1687 cm⁻¹ are consistent with the conjugated C=C and C=O bonds, respectively.

## Using OCT

The [Skill](skills/oct/SKILL.md) guides the explanation. The [MCP tools](skills/oct/references/drawing.md) draw structures and check whether the arrows account for the changes in bond orders and charges. You can focus on a single step or save the whole explanation as an offline web page.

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

Keep the checkout in place. In a new conversation, attach the problem and type `$oct` followed by the step you want explained.

For another agent that supports skills and MCP, install the [skill directory](skills/oct) and register the absolute path to `.venv/bin/oct-tutor` as a stdio server. On Windows, use `.venv\Scripts\oct-tutor.exe`.

## Figures and credits

The exam excerpts come from the Royal Society of Chemistry’s UK Chemistry Olympiad papers. We cropped the [2026 paper](https://edu.rsc.org/download?ac=546364#page=15) and typeset the reaction schemes and spectral data from the [2020 paper](https://edu.rsc.org/download?ac=515424#page=14) for clarity. Select the 2020 figure to view the original crop. The excerpts and their adaptations retain the papers’ CC BY-NC-SA terms. Author credits appear in the linked papers.

We laid out the mechanism figures separately in ChemDraw. OCT uses RDKit for previews by default. Automatic layouts will differ from these illustrations.

[Code license (MIT)](LICENSE) · [Mechanism tests](tests/test_ukcho.py)
