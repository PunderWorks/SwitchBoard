<h1 align="center">Switch Board</h1>

<p align="center">
  A small pass-through power board that lets a low-power switch turn a high-current supply on and off.
</p>

## Status

**In design.** No board has been ordered yet.

## What it is

Switch Board sits in a power line. Power comes in on one terminal block and goes out on another,
through a MOSFET. A small, low-power switch wired to the JST connector turns the MOSFET on and off,
so the switch never carries the load current itself.

## What's on the board

- **Power in and power out:** WAGO through-hole terminal blocks.
- **Switching:** a through-hole MOSFET.
- **Control switch:** a JST connector for the low-power on/off switch.
- **Two-layer PCB.**

There is no fuse on the board. It is meant to sit behind a blade fuse, which protects the wiring
and the board.

## Repository layout

| Path | Contents |
|---|---|
| [`PCB/`](PCB) | Stackup circuit design and KiCad layout |

## Development

The circuit is written in Stackup KDL and laid out in KiCad.

```bash
# Check the circuit
stackup check PCB/v1.x/switchboard/stackup/board.kdl

# Export the purchasing BOM
stackup bom PCB/v1.x/switchboard/stackup/board.kdl --locked -o switchboard-bom.csv
```
