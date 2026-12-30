# Drawing with OCT

Choose the smallest output that answers the question. Use a new absolute path in an existing folder. Never overwrite the student's drawing.

| Request | Tool |
| --- | --- |
| Identify an atom or bond | `inspect_structure(smiles)` gives working labels, neighbors, charge and formula. |
| Check a proposed step | `check_step(before, after, moves)` checks electron and atom bookkeeping. If it fails, follow the feedback to the first mismatch. |
| Draw a structure | `draw_structure(smiles, output)` writes a PNG or editable CDXML. For a hint, show only what the student already knows. |
| Draw one step | `draw_step(before, after, moves, output)` places the arrows on the starting structures. Choose PNG or editable CDXML. |
| Explain why A gives B | `explain_mechanism(title, answer, events, output)` makes an offline HTML page. Set `language` to `en` or `zh`. Use `context` for a short reference such as the problem number. |

Keep download links and file formats out of the figure. If the student asks for an editable drawing, deliver a separate `.cdxml` with the appropriate drawing tool.

## Write a worked explanation

Use a descriptive title that names the transformation. In notes, write one or two short paragraphs explaining the figure. The answer closes the final section with the conclusion the reader can apply. Leave out simulated student speech. When a question refers to a larger problem, `context` holds a short source label and `problem` can summarize the original task above the title. Leave both out of a standalone explanation. Preserve compound labels in `left` and `right`.

A note should explain a consequence of what the reader sees, such as why an oxygen has acquired a charge. Group arrows for simultaneous changes in one note when that reads better. Reserve `reason` for a distinct conclusion about an earlier event. Do not repeat the title or the answer in the notes.

## Specify every electron pair

Assign each explicit atom a unique map number and keep its identity across the step. Separate species with dots. Include the leaving group and give any transferred H its own number on both sides. Match atoms yourself when reading two structures independently. Tool-generated numbers are local labels.

Each `moves` entry reads from tail to head. One number identifies a nonbonding pair on an atom. Two numbers joined by a hyphen identify a bond. Keep all arrows of a concerted step in one event, even when the notes discuss them together. Use `kind` set to `resonance` only for contributors with the same sigma connections. The default is `reaction`.

For example, pass the following to `explain_mechanism` after choosing an unused output path. The oxygen lone pair forms a bond to the methyl carbon as the C–Br bond gives its pair to Br.

```json
{
  "title": "Bromide departure during substitution",
  "answer": "Bromine takes both electrons from the C–Br bond and leaves as Br⁻.",
  "language": "en",
  "output": "/tmp/oct-bromide.html",
  "events": [
    {
      "left": "Hydroxide and methyl bromide",
      "right": "Methanol and bromide",
      "before": "[OH-:1].[CH3:2][Br:3]",
      "after": "[OH:1][CH3:2].[Br-:3]",
      "moves": ["1>1-2", "2-3>3"],
      "notes": ["As hydroxide forms the new C–O bond, the C–Br bond breaks. Carbon never has five full bonds."]
    }
  ]
}
```

If a problem leaves the proton acceptor unspecified, describe the net proton loss. Name a particular base only with evidence or as a labeled illustration. A wavy O–H bond in an editable protonated carbonyl drawing leaves the double-bond geometry unspecified.

## Review stereochemistry in the finished figure

Choose a reference group whose configuration is known. For rings, follow the same two ring bonds in the same order at each center, then identify the substituent and the fourth neighbor, including an implicit H. Compare faces with the reference group. At a spiro center, specify which bond enters the second ring. A wedge on a different bond can be misleading.

Check the product against each statement in the explanation. For example, if two groups should be cis, verify that they are on the same face even after rotating the drawing. Distinguish ring face from axial or equatorial position. If the picture contradicts the evidence, fix the mapped structure and redraw every affected panel. If the configuration is unknown, remove the unsupported assignment. A passing `check_step` does not verify stereochemistry.

## Check the result

- Read the returned `preview_engine`. OCT normally previews with RDKit. If the student asked for ChemDraw, use a configured ChemDraw renderer or provide editable CDXML and say which preview you checked. Do not take over or restart the student's editor to make a preview.
- When making a handout, keep the product of the last step visible. The arrow panel shows the structure **before** the change. Use the paired result panel for the product, including its final charge and any specified stereochemistry. Give crowded steps their own row or page.
- Match every intermediate to the next starting structure. Account for introduced reagents, leaving groups, charge, hydrogens and isotope labels. A balanced step alone cannot establish the pathway, stereochemistry or continuity of a sequence.
- For a concerted step, compare each move with a visible arrow in the same panel. Keep the transferring H explicit for peracid epoxidation. If drawing fails, keep the original event and report the gap. Never omit the step or introduce an intermediate just to fit the arrows.
- Keep the shared skeleton in the same orientation and at a common scale where possible. Follow all four substituents through rotations before claiming retention or inversion. Verify any wedge, charge, label or comparison named in the text against the actual drawing.
- If the wedge moves to another bond, compare the arrangement of the same four groups in a common view. The wedge can change even when the stereocenter retains its geometry. If the stereochemistry is unspecified, say what remains undetermined. When the text assumes a viewing angle the output lacks, regenerate the page with a description that names the groups.
- Inspect the rendered result. Check that the two lone-pair dots are close to the atom and separate from each other and the tail. Each arrow should start at the intended pair or bond and point clearly to the target. Look for clipped labels, collisions and obscured charges.
- Confirm that the requested file exists. Report only a renderer confirmed by `preview_engine` or a verified provider record. CDXML alone identifies an editable format. If a check fails, repair the problem or say what remains unverified.
