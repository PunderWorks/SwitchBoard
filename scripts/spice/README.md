# SPICE checks

`switchboard_sim.py` simulates the high-side switch in `PCB/v1.x/switchboard/stackup/board.kdl` with
KiCad's bundled ngspice (no Python packages needed).

```bash
python3 scripts/spice/switchboard_sim.py            # every scenario; exits 1 on any failure
python3 scripts/spice/switchboard_sim.py --no-cgs   # without C_GS, to show what it prevents
```

| Scenario | What it asserts |
|---|---|
| `insert` | Battery plugged in with the switch open (12 and 25.2 V; 10 µs, 100 µs and 1 ms edges; Crss 170 pF, 1 nF and 3.3 nF): VOUT stays under 1 V and \|VGS\| under 1 V |
| `on` | Switch closed with a 10 A load at 12, 18, 21.6 and 25.2 V, VGS(th) 1.5 and 2.5 V: on within 5 ms, VIN-VOUT under 0.25 V, VGS under the zener's 14.25 V minimum |
| `off` | Switch opened with a 10 A load: VOUT falls below 10 % within 10 ms |
| `inrush` | Switch closed into 100, 470 and 1000 µF: peak current under Q1's 240 A IDM |

Models are generic: a Level-1 PMOS fitted to the SUP70101EL's RDS(on) and capacitances (its
square law overstates RDS(on) at low VGS, so the 12 V drop is pessimistic), a fitted 15 V zener,
and a 30 mΩ + 1 µH battery and harness. Nothing models temperature or the real battery.

Keeping it in sync: the netlist mirrors `board.kdl` by hand. Update `VALUES` and `netlist()` when
those values or that topology change.

`ngspice_harness.py` and `spice_lib.py` are copied from the `pcb-design` skill.
