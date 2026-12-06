# Switch Board

A small two-layer PCB that passes power straight through and uses a MOSFET so a low-power
switch can turn that power on and off. There is no firmware and no microcontroller in this repo.

## Design constraints

- **Pass-through power, switched by a MOSFET.** Power in and power out are on WAGO through-hole
  terminal blocks. The MOSFET is through-hole. The low-power control switch connects through a
  JST connector.
- **No fuse on the board.** A blade fuse sits upstream of this board. Size traces, copper and the
  MOSFET for that fuse's rating (the most current the board can see before the fuse blows), not
  for the nominal load.
- **Two layers.** Keep the board two-layer; use copper pours on both sides for the power path.
- Keep it simple. Don't add parts that the job doesn't need.

## Hardware design

Hardware work (circuit, parts, Stackup KDL, KiCad layout, BOM, fab orders) follows the
`pcb-design` skill.

- The circuit source is `PCB/v1.x/switchboard/stackup/board.kdl`. Run
  `stackup check PCB/v1.x/switchboard/stackup/board.kdl`, then sync the PCB with the Stackup
  KiCad plugin.
- Parts come from the Stackup library pinned in `manifest.kdl` (`stackup-eda/library`). A part
  that isn't specific to Switch Board belongs there, not in the board's `parts.kdl`.
- Prefer common parts (several makers, broadly stocked, one package per name).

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
