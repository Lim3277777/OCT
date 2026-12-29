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

## Make the explanation visible

Use the student's question for `title`. Give the direct conclusion in `answer`, which appears first on the final panel. Use `left` and `right` to identify the structures. Include one or more short `notes` as needed. A single note can explain two simultaneous arrows. An earlier panel may use `reason` for a separate intermediate inference.

Point to the feature that distinguishes the alternatives. If a student expects inversion, identify the carbon bearing the leaving group and trace the bonds at the stereocenter. Refer to a solid wedge only after confirming what it connects in both views. If the question is why a group leaves, show its protonation state and compare the species that would depart without that proton. Do not recite the arrows as a substitute for the explanation.

## Specify every electron pair

Assign each explicit atom a unique map number and keep its identity across the step. Separate species with dots. Include the leaving group and give any transferred H its own number on both sides. Match atoms yourself when reading two structures independently. Tool-generated numbers are local labels.

Each `moves` entry reads from tail to head. One number identifies a nonbonding pair on an atom. Two numbers joined by a hyphen identify a bond. Keep all arrows of a concerted step in one event, even when the notes discuss them together. Use `kind` set to `resonance` only for contributors with the same sigma connections. The default is `reaction`.

For example, pass the following to `explain_mechanism` after choosing an unused output path. The oxygen lone pair forms a bond to the methyl carbon as the C–Br bond gives its pair to Br.

```json
{
  "title": "Why does bromine leave as bromide?",
  "answer": "Bromine keeps both electrons from the C–Br bond, so it leaves with a charge of −1.",
  "language": "en",
  "output": "/tmp/oct-bromide.html",
  "events": [
    {
      "left": "Hydroxide and methyl bromide",
      "right": "Methanol and bromide",
      "before": "[OH-:1].[CH3:2][Br:3]",
      "after": "[OH:1][CH3:2].[Br-:3]",
      "moves": ["1>1-2", "2-3>3"],
      "notes": ["The two arrows show one concerted substitution. The methyl carbon never forms a five-bonded intermediate."]
    }
  ]
}
```

## Check the result

- Match every intermediate to the next starting structure. Account for introduced reagents, leaving groups, charge, hydrogens and isotope labels. A balanced step alone cannot establish the pathway, stereochemistry or continuity of a sequence.
- Keep the shared skeleton in the same orientation and at a common scale where possible. Follow all four substituents through rotations before claiming retention or inversion. Verify any wedge, charge, label or comparison named in the text against the actual drawing.
- If the wedge moves to another bond, compare the arrangement of the same four groups in a common view. The wedge can change even when the stereocenter retains its geometry. If the stereochemistry is unspecified, say what remains undetermined. When the text assumes a viewing angle the output lacks, regenerate the page with a description that names the groups.
- Inspect the rendered result. Check that the two lone-pair dots are close to the atom and separate from each other and the tail. Each arrow should start at the intended pair or bond and point clearly to the target. Look for clipped labels, collisions and obscured charges.
- Confirm that the requested file exists. Report only a renderer confirmed by `preview_engine` or a verified provider record. CDXML alone identifies an editable format. If a check fails, repair the problem or say what remains unverified.
