<h1 align="center">Switch Board</h1>

<p align="center">
  A small pass-through power board that lets a low-power switch turn a high-current supply on and off.
</p>

## Status

**In design.** No board has been ordered yet.

## What it is

Switch Board sits in a power line from a FLEX 24 V battery. Power comes in on one terminal block
and goes out on another, through a P-channel MOSFET on the positive side. A small, low-power switch
wired to the JST connector turns the MOSFET on and off, so the switch never carries the load
current itself (it carries about 1.3 mA).

## Ratings

| | |
|---|---|
| Input | FLEX 24 V battery (6S Li-ion, 25.2 V full); works from 12 V up |
| Current | 10 A maximum |
| Voltage drop at 10 A | about 0.1 V (Q1 RDS(on) 10 mΩ max at 25 °C) |
| Q1 heat at 10 A | about 1.6 W worst case, roughly 65 °C above ambient with no heatsink |
| Off-state drain | under 1 µA (no current flows with the switch open) |

## What's on the board

| Ref | Part | Purpose |
|---|---|---|
| J1, J2 | WAGO 2601-1102 | Power in and power out, 24-16 AWG wire. Pin 1 +24 V, pin 2 GND |
| J3 | JST XH 2-pin (B2B-XH-A) | Low-power on/off switch: closing pin 1 to pin 2 turns the output on |
| Q1 | Vishay SUP70101EL, TO-220 | High-side P-channel MOSFET switch, -100 V, 10.1 mΩ |
| R1, R2 | 10 kΩ 0805 | Gate divider: holds Q1 off when the switch is open; sets VGS to half of VIN when closed |
| D1 | MMSZ5245B, 15 V zener | Gate-source clamp against spikes on the switch wire |
| C1 | 100 nF 50 V X7R 0805 | Keeps Q1 off while the battery is plugged in; softens turn-on |

There is no fuse on the board. It is meant to sit behind a blade fuse, which protects the wiring
and the board. There is no reverse-polarity protection either: if the input is wired backwards,
the MOSFET's body diode passes it straight to the load.

## Repository layout

| Path | Contents |
|---|---|
| [`PCB/v1.x/switchboard/`](PCB/v1.x/switchboard) | Stackup circuit design (`stackup/`), KiCad layout, and datasheets |
| [`scripts/spice/`](scripts/spice) | ngspice simulation of the switch |

## Development

The circuit is written in Stackup KDL and laid out in KiCad.

```bash
# Check the circuit
stackup check PCB/v1.x/switchboard/stackup/board.kdl

# Export the purchasing BOM
stackup bom PCB/v1.x/switchboard/stackup/board.kdl --locked -o switchboard-bom.csv

# Simulate the switch (needs KiCad installed for its ngspice)
python3 scripts/spice/switchboard_sim.py
```
