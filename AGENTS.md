# Switch Board

A small two-layer PCB that passes power straight through and uses a MOSFET so a low-power
switch can turn that power on and off. There is no firmware and no microcontroller in this repo.

## Design constraints

- **Supply:** a FLEX 24 V battery, a 6S Li-ion pack (25.2 V full, 21.6 V nominal). The design is
  checked from 12 V to 25.2 V.
- **Current:** 10 A maximum, the rating of the slip ring downstream.
- **High-side P-channel switch.** Power in and power out are on WAGO 2601-1102 through-hole
  terminal blocks, through a Vishay SUP70101EL (TO-220). GND passes straight through, so the
  load's ground never floats. A remote switch on a JST XH 3-pin header (1 BAT+, 2 SW, 3 GND: the
  same pinout as DroidPowerSense's pins 1-3, so lit switches work) drives a 2N7000 that pulls the
  gate low to turn the output on.
- **Every part is through-hole.** The board may be milled on a Makera CNC without plated holes,
  so power pours go on the bottom (the soldered side), mirrored on top for a plated fab board.
- **Two M3 mounting holes**, board-only KiCad footprints with copper keep-outs. Stackup doesn't
  place them, and a sync keeps them.
- **No fuse on the board.** A blade fuse sits upstream and is sized for the wiring.
- **Two layers.** Use copper pours on both sides for the 10 A path.
- Keep it simple. Don't add parts that the job doesn't need.

## Hardware design

Hardware work (circuit, parts, Stackup KDL, KiCad layout, BOM, fab orders) follows the
`pcb-design` skill.

- The circuit source is `PCB/v1.x/switchboard/stackup/board.kdl`. Run
  `stackup check PCB/v1.x/switchboard/stackup/board.kdl`, then sync the PCB with the Stackup
  KiCad plugin.
- Two KiCad layouts share that circuit: `PCB/v1.x/switchboard/` (single-sided routing, for the
  Makera) and `PCB/v1.x/switchboard-jlc/` (plated two-layer, for JLCPCB). The JLC board's
  `.stackup_sch` points at `../switchboard/stackup/board.kdl`; sync both after a circuit change.
  The JLC board's WAGO pads are widened to 1.9 mm for JLCPCB's annular-ring minimum.
- Parts come from the Stackup library pinned in `manifest.kdl` (`stackup-eda/library`). A part
  that isn't specific to Switch Board belongs there, not in the board's `parts.kdl`.
- Prefer common parts (several makers, broadly stocked, one package per name).
- Manufacturer datasheets for every part are in `PCB/v1.x/switchboard/datasheets/`, with their
  source URL and hash in `manifest.json`.
- `scripts/spice/switchboard_sim.py` simulates the switch (insertion, on, off, inrush). Its netlist
  mirrors `board.kdl` by hand: rerun it, and update it, whenever a value or the topology changes.

## Purchasing BOM

The electrical design is the source for purchasing. Export its BOM with
`stackup bom PCB/v1.x/switchboard/stackup/board.kdl --locked -o switchboard-bom.csv`. The CSV has
separate references, quantity, value, footprint, manufacturer, MPN and distributor columns.
Keep `value=` human-readable; specify exact purchasing choices with `manufacturer=`,
`mpn=` and distributor fields on each placement. A `hand=#true` placement remains
in the purchasing BOM and is marked `DNP` for outsourced assembly.

## Git workflow

**All changes must go through pull requests — never push directly to `main`.**

1. Create a feature branch, make your changes, then open a PR.
2. Push branches and create PRs with:
   ```
   git push thePunderWoman <branch>
   gh pr create ...
   ```
3. Once a PR lands, delete the local feature branch. This repo always rebase merges — `main`
   never gets a merge commit for the PR, so `git branch -d` (and `--merged` checks) won't
   recognize the branch as merged even though its content has landed. Confirm via
   `git log --oneline` (look for the PR's commit/title on `main`) or
   `gh pr view <branch> --json state`, then use `git branch -D <branch>` to remove it.
