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
current itself. Lit switches work too.

## Ratings

| | |
|---|---|
| Input | FLEX 24 V battery (6S Li-ion, 25.2 V full); works from 12 V up |
| Current | 10 A maximum |
| Voltage drop at 10 A | about 0.1 V (Q1 RDS(on) 10 mΩ max at 25 °C) |
| Q1 heat at 10 A | about 1.6 W worst case, roughly 65 °C above ambient with no heatsink |
| Off-state drain | under 1 µA with the switch open |
| Switch lead current | about 1.4 mA at 25 V, plus a lit switch's lamp |

## Remote switch (J3)

J3 is a JST XH 3-pin header with the same pinout as pins 1-3 of DroidPowerSense's switch header, so
the same switch harness fits both boards.

| J3 pin | Signal | Plain switch | Lit switch, 3-terminal (+ / ACC / GND) |
|---|---|---|---|
| 1 | `BAT+` | one side | + |
| 2 | `SW` | other side | ACC |
| 3 | `GND` | — | GND |

- `BAT+` is battery voltage, behind the upstream blade fuse. The switch lead carries only a couple of
  milliamps plus the lamp, so 22-26 AWG is fine.
- A lit switch's lamp runs from the battery: buy the **24 V** version.
- There is no pin 4. DroidPowerSense's pin 4 is +5 V for switches with separate LED terminals; this
  board has no 5 V supply, so those switches' LEDs aren't supported here.

## Bill of materials

One board. Prices and stock checked 2026-12-06.

| Qty | Ref | Part | Manufacturer | MPN | DigiKey | Mouser | LCSC |
|---|---|---|---|---|---|---|---|
| 2 | J1, J2 | Lever terminal block, 2-pole, 3.5 mm, horizontal entry, 24-16 AWG | WAGO | 2601-1102 | [2946-2601-1102-ND](https://www.digikey.com/en/products/detail/wago-corporation/2601-1102/17122694) | [1089-2601-1102](https://www.mouser.com/ProductDetail/WAGO/2601-1102) | C7509568 |
| 1 | J3 | JST XH header, 3-pin, 2.5 mm, top entry, through-hole | JST | B3B-XH-A(LF)(SN) | [455-2248-ND](https://www.digikey.com/en/products/detail/jst-sales-america-inc/B3B-XH-A/1651046) | [306-B3BXHALFSNP](https://www.mouser.com/ProductDetail/JST-Commercial/B3B-XH-ALFSN) | C144394 |
| 1 | Q1 | P-channel MOSFET, -100 V, 10.1 mΩ, TO-220AB | Vishay Siliconix | SUP70101EL-GE3 | [SUP70101EL-GE3-ND](https://www.digikey.com/en/products/detail/vishay-siliconix/SUP70101EL-GE3/7622840) | [78-SUP70101EL-GE3](https://www.mouser.com/ProductDetail/Vishay-Semiconductors/SUP70101EL-GE3) | C5932059 |
| 1 | Q2 | N-channel MOSFET, 60 V, SOT-23 | Diodes Inc. | 2N7002-7-F | [2N7002-FDICT-ND](https://www.digikey.com/en/products/detail/diodes-incorporated/2N7002-7-F/717681) | [621-2N7002-F](https://www.mouser.com/ProductDetail/Diodes-Incorporated/2N7002-7-F) | C85049 |
| 1 | D1 | Zener diode, 15 V, 500 mW, SOD-123 | onsemi | MMSZ5245BT1G | [MMSZ5245BT1GOSCT-ND](https://www.digikey.com/en/products/detail/onsemi/MMSZ5245BT1G/919762) | [863-MMSZ5245BT1G](https://www.mouser.com/ProductDetail/onsemi/MMSZ5245BT1G) | C129730 |
| 2 | R1, R2 | Resistor, 10 kΩ, 1 %, 0805 | Yageo | RC0805FR-0710KL | [311-10.0KCRCT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0710KL/727535) | [603-RC0805FR-0710KL](https://www.mouser.com/ProductDetail/YAGEO/RC0805FR-0710KL) | C84376 |
| 2 | R3, R4 | Resistor, 100 kΩ, 1 %, 0805 | Yageo | RC0805FR-07100KL | [311-100KCRCT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100KL/727544) | [603-RC0805FR-07100KL](https://www.mouser.com/ProductDetail/YAGEO/RC0805FR-07100KL) | C96346 |
| 2 | C1, C2 | Capacitor, 100 nF, 50 V, X7R, 0805 | Yageo | CC0805KRX7R9BB104 | [311-1140-1-ND](https://www.digikey.com/en/products/detail/yageo/CC0805KRX7R9BB104/302874) | [603-CC805KRX7R9BB104](https://www.mouser.com/ProductDetail/YAGEO/CC0805KRX7R9BB104) | C49678 |

Stock on 2026-12-06:

- **DigiKey has everything in stock.** It's the one-stop order.
- **Mouser** is out of the WAGO 2601-1102 (restock due 2026-12-11) and the B3B-XH-A (restock
  2027-01-26), and has only 415 of the MMSZ5245BT1G.
- The resistors, capacitors and 2N7002 cost cents; buy 10 of each as spares.

Mating parts for the switch lead (not on the board): JST XHP-3 housing and SXH-001T-P0.6 crimp
contacts (22-28 AWG; JST XH datasheet), or a pre-crimped XH 3-pin lead.

There is no fuse on the board. It is meant to sit behind a blade fuse, which protects the wiring
and the board. There is no reverse-polarity protection either: if the input is wired backwards,
the MOSFET's body diode passes it straight to the load.

The BOM above matches `stackup bom PCB/v1.x/switchboard/stackup/board.kdl --locked`; regenerate
and compare it after any part change.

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
