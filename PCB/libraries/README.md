# Shared KiCad libraries

Footprints (`*.pretty/`) and artwork used by every Switch Board version. Each board's
`fp-lib-table` points here with `${KIPRJMOD}/../../libraries/...`, so the paths work on any
machine that has the repo.

- `logos/PunderWorks-black.png` is the PunderWorks logo (from the org's `.github` assets).
- `SwitchBoard.pretty/PunderWorks_Logo_9mm.kicad_mod` is generated from it; don't edit it by hand.
  Regenerate with:

  ```bash
  python3 scripts/make_logo_footprint.py PCB/libraries/logos/PunderWorks-black.png 9 \
      PCB/libraries/SwitchBoard.pretty/PunderWorks_Logo_9mm.kicad_mod
  ```
