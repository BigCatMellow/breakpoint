# Scratch formation database builder

`build_formation_study.py` reads a hash-pinned forge and creates a standalone
gameplay DB container in the repository's ignored `private/` directory.
It uses the reviewed knowledgebase reader and Oodle encoder already used for
the Wolf prototype. It performs no forge repack or live installation.

Provide a JSON plan with the input forge's full SHA-256 and an explicit
list of existing formation records. Each edit needs a target, an existing
larger donor and descriptor names from the target's original slots. For the
three-to-five Wolf prototype one edit is:

```json
{
  "input_sha256": "<expected SHA-256 of the source forge>",
  "edits": [
    {
      "target": "FC_HUNTER_[2RFLM]_[1RUSH]",
      "donor": "FC_HUNTER_RAID_RD_[3RFLM]_[2RUSHER]",
      "add": ["TGT_Rifleman_Hunter", "TGT_Rusher_hunter"]
    }
  ]
}
```

The donor supplies the complete slot framing and geometry. The rebuilt
formation keeps the target ID and original descriptor order. The extra
slots reuse target descriptors. A host can reuse one formation across
several encounters. Review the effect of each target independently
before accepting a plan.

```powershell
python tools/patrol_probe/build_formation_study.py $game $kb $sourceForge $plan $output
```

Run from the repository root. Provide a new output filename in `private/`.
The script requires Windows Python and a copy of the expected input forge
or a live forge accessible for read-only hashing. The approved two-Wolf
plan reproduced the previously installed package's inner DB container
byte for byte from its retained original forge. New targets still require
scope review, scratch forge verification, specific installation approval
and gameplay checks.
