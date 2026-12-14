<h1 align="center">Switch Board</h1>

<p align="center">
  <img src="PCB/assets/SwitchBoard-v1.1-front.png" alt="Switch Board v1.1, front: the JST-XH switch header along the top edge with B, S, G and L above its pins, the switch-input resistors and capacitor beside it, and below them the 7805 regulator row (R5, C4, U1, C3); the gate resistors, zener and capacitor, the TO-220 P-channel MOSFET and the 2N7000 in the middle; WAGO lever terminals for power in (left) and out (right); an M3 hole in each corner; and the PunderWorks logo with SWITCH BOARD v1.1, 24V 10A MAX along the bottom" width="49%">
  <img src="PCB/assets/SwitchBoard-v1.1-rear.png" alt="Switch Board v1.1, back: the through-hole solder joints, the VIN, VOUT and GND copper pours with their stitching vias, the B BAT+ / S SWITCH / G GND / L LED+ key for the switch header, and an M3 mounting hole in each corner" width="49%">
</p>

<p align="center">
  A small pass-through power board that lets a low-power switch turn a high-current supply on and off.
</p>

## Status

**First board assembled** (v1.1, from JLCPCB, 2026-12-14). Not yet tested; see
[First-board checks](#first-board-checks).

<p align="center">
  <img src="PCB/assets/SwitchBoard-v1.1-assembled.jpg" alt="Photo of an assembled Switch Board v1.1: the white JST-XH switch header along the top edge, the upright blue resistors and black capacitors beside it, the 7805 regulator and yellow 470 nF capacitor on the right, the TO-220 P-channel MOSFET in the middle with the 2N7000 beside it, and grey WAGO lever terminals with orange levers for power in (left) and out (right)" width="70%">
</p>

The bare board, front and back:

<p align="center">
  <img src="PCB/assets/SwitchBoard-v1.1-front-bare.jpg" alt="Photo of a bare Switch Board v1.1 from JLCPCB, front: blue solder mask with white silkscreen, unpopulated copper pads for J3 (B S G L) along the top, the R/C/U1/Q2 footprints in the middle, Q1 between the J1 IN and J2 OUT terminal footprints, an M3 hole in each corner, and the PunderWorks logo with SWITCH BOARD v1.1, 24V 10A MAX along the bottom" width="49%">
  <img src="PCB/assets/SwitchBoard-v1.1-rear-bare.jpg" alt="Photo of a bare Switch Board v1.1 from JLCPCB, back: blue solder mask over the copper pours, the through-hole pads, tented stitching vias, the B BAT+ / S SWITCH / G GND / L LED+ key, and an M3 hole in each corner" width="49%">
</p>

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
| Switch lead current | about 1.4 mA at 25 V (plus the lamp, for a 3-terminal lit switch) |
| On-state current | the switch lead's 1.4 mA, plus the 7805's 3-6.5 mA and the switch LED's 10-24 mA |

## Remote switch (J3)

J3 is a JST XH 4-pin header with the same pinout as DroidPowerSense's switch header, so the same
switch harness fits both boards.

| J3 pin | Signal | Plain switch | Lit switch, separate LED terminals | Lit switch, 3-terminal (+ / ACC / GND) |
|---|---|---|---|---|
| 1 | `BAT+` | one side | one contact | + |
| 2 | `SW` | other side | other contact | ACC |
| 3 | `GND` | — | LED − | GND |
| 4 | `LED+` | — | LED + | — |

- `BAT+` is battery voltage, behind the upstream blade fuse. The switch contacts carry only about
  1.4 mA, so any small switch works, and 22-26 AWG is fine for the lead.
- `LED+` is 5 V from a 7805 (U1) through a 150 Ω resistor (R5). The 7805 runs from the switched
  output, so the LED lights only while the output is on, and draws nothing while it's off.
- **Switches with separate LED terminals** are the intended kind. A 3-6 V LED with a built-in
  resistor (Adafruit 915) runs slightly dimmer in series with R5. A bare LED with no resistor
  (E-Switch PVA6L, "base voltage" LED) is held to 24 mA at most. Use a latching (on/off) switch:
  a momentary one keeps the output on only while held.
- A 3-terminal lit switch still works on pins 1-3, but its lamp runs from the battery: buy the
  **24 V** version.

## Bill of materials

One board, every part through-hole. Prices and stock checked 2026-12-06.

| Qty | Ref | Part | Manufacturer | MPN | DigiKey | Mouser | LCSC |
|---|---|---|---|---|---|---|---|
| 2 | J1, J2 | Lever terminal block, 2-pole, 3.5 mm, horizontal entry, 24-16 AWG | WAGO | 2601-1102 | [2946-2601-1102-ND](https://www.digikey.com/en/products/detail/wago-corporation/2601-1102/17122694) | [1089-2601-1102](https://www.mouser.com/ProductDetail/WAGO/2601-1102) | C7509568 |
| 1 | J3 | JST XH header, 4-pin, 2.5 mm, top entry | JST | B4B-XH-A(LF)(SN) | [search](https://www.digikey.com/en/products/result?keywords=B4B-XH-A%28LF%29%28SN%29) | [search](https://www.mouser.com/c/?q=B4B-XH-A%28LF%29%28SN%29) | [C144395](https://www.lcsc.com/product-detail/C144395.html) |
| 1 | U1 | Linear regulator, 5 V, 1 A, TO-220 | onsemi | MC7805CTG | [search](https://www.digikey.com/en/products/result?keywords=MC7805CTG) | [search](https://www.mouser.com/c/?q=MC7805CTG) | [C22456](https://www.lcsc.com/product-detail/C22456.html) |
| 1 | Q1 | P-channel MOSFET, -100 V, 10.1 mΩ, TO-220AB | Vishay Siliconix | SUP70101EL-GE3 | [SUP70101EL-GE3-ND](https://www.digikey.com/en/products/detail/vishay-siliconix/SUP70101EL-GE3/7622840) | [78-SUP70101EL-GE3](https://www.mouser.com/ProductDetail/Vishay-Semiconductors/SUP70101EL-GE3) | [C5932059](https://www.lcsc.com/product-detail/C5932059.html) |
| 1 | Q2 | N-channel MOSFET, 60 V, 200 mA, TO-92 | onsemi | 2N7000TA | [2N7000TACT-ND](https://www.digikey.com/en/products/detail/onsemi/2N7000TA/976605) | [512-2N7000TA](https://www.mouser.com/ProductDetail/onsemi/2N7000TA) | [C107290](https://www.lcsc.com/product-detail/C107290.html) |
| 1 | D1 | Zener diode, 15 V, 500 mW, DO-35 | onsemi | 1N5245BTR | [1N5245BFSCT-ND](https://www.digikey.com/en/products/detail/onsemi/1N5245BTR/977605) | [78-1N5245B](https://www.mouser.com/ProductDetail/Vishay-Semiconductors/1N5245B-TR) (Vishay 1N5245B-TR, same part) | [C258183](https://www.lcsc.com/product-detail/C258183.html) |
| 2 | R1, R2 | Resistor, 10 kΩ, 1 %, 1/4 W, metal film, axial (6.3 × 2.4 mm body) | Yageo | MFR-25FTE52-10K | [13-MFR-25FTE52-10KCT-ND](https://www.digikey.com/en/products/detail/yageo/MFR-25FTE52-10K/9139722) | [603-MFR-25FTE52-10K](https://www.mouser.com/ProductDetail/YAGEO/MFR-25FTE52-10K) | [C172967](https://www.lcsc.com/product-detail/C172967.html) |
| 1 | R5 | Resistor, 150 Ω, 1 %, 1/4 W, metal film, axial (6.3 × 2.4 mm body) | Yageo | MFR-25FTE52-150R | [search](https://www.digikey.com/en/products/result?keywords=MFR-25FTE52-150R) | [search](https://www.mouser.com/c/?q=MFR-25FTE52-150R) | [C172973](https://www.lcsc.com/product-detail/C172973.html) |
| 2 | R3, R4 | Resistor, 100 kΩ, 1 %, 1/4 W, metal film, axial (6.3 × 2.4 mm body) | Yageo | MFR-25FTE52-100K | [13-MFR-25FTE52-100KCT-ND](https://www.digikey.com/en/products/detail/yageo/MFR-25FTE52-100K/9139714) | [603-MFR-25FTE52-100K](https://www.mouser.com/ProductDetail/YAGEO/MFR-25FTE52-100K) | [C172965](https://www.lcsc.com/product-detail/C172965.html) |
| 3 | C1, C2, C4 | Capacitor, 100 nF, 50 V, X7R, radial MLCC, 2.5 mm lead spacing | Vishay BCcomponents | K104K15X7RF53L2 | [BC3324-ND](https://www.digikey.com/en/products/detail/vishay-beyschlag-draloric-bc-components/K104K15X7RF53L2/2820506) | [594-K104K15X7RF53L2](https://www.mouser.com/ProductDetail/Vishay-BC-Components/K104K15X7RF53L2) | [C1620173](https://www.lcsc.com/product-detail/C1620173.html) |
| 1 | C3 | Capacitor, 470 nF, 50 V, X7R, radial MLCC, 5.0 mm lead spacing | Vishay BCcomponents | K474K20X7RF53H5 | [search](https://www.digikey.com/en/products/result?keywords=K474K20X7RF53H5) | [search](https://www.mouser.com/c/?q=K474K20X7RF53H5) | [C1635510](https://www.lcsc.com/product-detail/C1635510.html) |

Stock checked 2026-12-06 (U1, C3, R5 and the 4-pin J3 rechecked 2026-12-07):

- **DigiKey** has every part in stock (the JST headers weren't confirmed by the stock check, but
  they are staples there). It's the one-stop order.
- **Mouser** has everything except the WAGO 2601-1102 (restock due 2026-12-11).
- **LCSC** is out of the 100 kΩ MFR-25FTE52-100K and the 470 nF K474K20X7RF53H5, and lists the
  WAGO only through JLCPCB; it has just 500 of the 1N5245BTR, 820 of the 2N7000TA and 1,200 of
  the 150 Ω resistor.
- Any 1/4 W, 1 % metal-film resistor with a body no bigger than 6.3 × 2.5 mm fits R1-R5. Any
  100 nF, 50 V X7R radial capacitor with 2.5 mm lead spacing fits C1, C2 and C4; any 0.33-1 µF,
  50 V X7R radial with 5.0 mm lead spacing and a body up to 5.1 × 3.2 mm fits C3.
- U1: ST's L7805CV is the same part in the same pinout (input, ground, output; tab is ground).
  Any TO-220 7805 rated for 35 V in fits.
- The resistors, capacitors, zener, 2N7000 and 7805 cost cents. Buy 10 of each as spares.

Not on the BOM: four M3 screws and standoffs for the mounting holes.

Mating parts for the switch lead (not on the board): a JST XHP-4 housing and SXH-001T-P0.6 crimp
contacts (22-28 AWG; JST XH datasheet), or a pre-crimped XH 4-pin lead.

There is no fuse on the board. It is meant to sit behind a blade fuse, which protects the wiring
and the board. There is no reverse-polarity protection either: if the input is wired backwards,
the MOSFET's body diode passes it straight to the load.

The BOM above matches `stackup bom PCB/v1.x/stackup/board.kdl --locked`; regenerate
and compare it after any part change.

## Board (v1.1)

[`PCB/v1.x/switchboard-jlc.kicad_pcb`](PCB/v1.x/switchboard-jlc.kicad_pcb) is the layout: a
plated two-layer board from JLCPCB. Every part is through-hole, fitted on the top and
hand-soldered. Its `.stackup_sch` points at `stackup/board.kdl`, the circuit the BOM above comes
from. (An earlier
single-sided layout for a milled board was dropped in v1.1.)

- 39.8 × 39.6 mm, two layers, 1 oz copper. Four unplated M3 holes, one in each corner, 3.65 mm
  in from both edges (the bottom-left one 3.5 mm from the bottom, to clear J1), with copper kept
  3.5 mm from each center.
- Q1's source pin sits on the + row of both terminals, so each 10 A net runs straight across the
  board on both layers:
  - VIN: J1+ to Q1's source (bottom pin). The pour is 5 mm tall.
  - VOUT: Q1's drain (middle pin) to J2+. The pour is 5.4 mm tall.
  - GND: J1− to J2− along the bottom edge, 11 mm tall.
  Stitching vias (0.4 mm drill, tented) tie the two layers together.
- Power goes in on the left (J1) and out on the right (J2). On both terminals +24 V is the top
  pole and GND the bottom one; + and − are marked beside each terminal.
- The mounting holes are KiCad *board-only* footprints, so they stay off the BOM and a Stackup
  sync leaves them alone.
- Power pads connect solid to the pours. The control parts and their GND/VIN pads use thermal
  spokes, so they hand-solder easily. The WAGO pins need a hot iron.
- Zone priorities (VOUT 4, VIN 3, GND 2, control pours 1-0) decide which pour gives way around
  Q1's pins.
- The board's J1 and J2 pads are 1.9 × 2.3 mm (the stock land is 1.5 mm wide). With WAGO's
  1.2 mm hole (datasheet p. 2), the stock pad leaves a 0.15 mm ring, under JLCPCB's 0.18 mm
  minimum ([capabilities](https://jlcpcb.com/capabilities/pcb-capabilities)). Stackup sync keeps
  the wider pads; a sync that swaps the footprint would bring back the narrow ones.
- Design rules are set for JLCPCB with margin: 0.15 mm track and space, 0.3 mm drill, 0.18 mm
  annular ring, 0.4 mm copper to edge.
- J3 runs along the top edge. Under it, a row holds the switch-LED supply: R5 below J3's LED pin,
  C4, U1 (the 7805, input on the right) and C3. C3 stands on an arm of the VOUT pour that runs up
  the right edge.
- Silkscreen: IN/OUT and +/− at the terminals, and B / S / G / L above J3's pins 1-4 on the front.
  A key on the back, under the top-left hole, spells them out: BAT+, SWITCH, GND, LED+.
- Signal traces are routed by hand. DRC is clean with every net connected.

### Ordering from JLCPCB

The fab files are in [`PCB/v1.x/production/`](PCB/v1.x/production),
in the same layout PowerBoards uses. `scripts/export_production.sh` regenerates them, and it won't
export unless DRC reports no errors and no unconnected pads.

| Path | Contents |
|---|---|
| `jlcpcb/switchboard-jlc-gerbers.zip` | **Upload this.** Gerbers (Protel extensions), PTH/NPTH drills, drill maps, job file |
| `gerbers/` | The same files, unzipped |
| `bom/switchboard-jlc-bom.csv` | Purchasing BOM (`stackup bom --locked`) |
| `placement/switchboard-jlc-pos.csv` | Placement file (not needed for bare boards) |
| `switchboard-v1.1.zip`, `switchboard-v1.1_*.csv`, `netlist.ipc` | The Fabrication Toolkit's JLCPCB set, if JLCPCB ever assembles it |

Order settings:
- Layers: 2
- Size: 39.9 × 39.7 mm, as JLCPCB measures it with the outline's line width
- Thickness: 1.6 mm
- Outer copper: 1 oz
- Surface finish: lead-free HASL or ENIG
- Assembly: none
- Mark on PCB: "Remove Mark" if you don't want JLCPCB's order number printed on the board (the
  board has no spot reserved for it).

Buy the parts from the BOM above; see its stock notes. DigiKey is the one-stop order. Any 2N7000 in TO-92 fits Q2;
spread straight leads to the footprint's 2.54 mm pitch.

### First-board checks

1. Before fitting anything, check with a meter that VIN, VOUT and GND are not shorted to each
   other, from J1 and J2.
2. Fit the parts. Check orientation: D1's band (cathode) on the pad marked K; Q2's flat side as
   the silkscreen shows; Q1's metal tab toward J2; U1's metal tab down, toward Q2.
3. Power from a current-limited bench supply at 12 V, with the switch open. The output stays at
   0 V, and the input draws under 1 µA.
4. Close the switch with no switch LED connected. The output rises to the input, and the input
   draws about 4 mA at 12 V (VIN / 20 kΩ plus VIN / 200 kΩ, plus the 7805's 3.2 mA typical).
   Repeat at 25.2 V (about 4.6 mA). J3 pin 4 reads about 5 V with nothing on it.
5. Connect the lit switch's LED to J3 pins 4 (+) and 3 (−). It lights only while the output is on.
   U1 stays warm to the touch, not hot.
6. Open the switch. The output falls within about 30 ms.
7. Plug in a charged 6S pack with the switch open. The output stays off (C1 holds Q1's gate).
8. Load to 10 A and let it settle. Q1 should run about 65 °C above ambient, and the voltage drop
   from J1+ to J2+ should be about 0.1 V.

## Repository layout

| Path | Contents |
|---|---|
| [`PCB/v1.x/`](PCB/v1.x) | Stackup circuit (`stackup/`), datasheets, the KiCad layout (`switchboard-jlc.kicad_pcb`) and its production files (`production/`) |
| [`PCB/libraries/`](PCB/libraries) | Footprints shared by every board version (the PunderWorks logo) |
| [`scripts/spice/`](scripts/spice) | ngspice simulation of the switch |
| [`scripts/export_production.sh`](scripts/export_production.sh) | Regenerates the JLCPCB board's `production/` files |
| [`scripts/make_logo_footprint.py`](scripts/make_logo_footprint.py) | Turns the logo PNG into its silkscreen footprint |

## Development

The circuit is written in Stackup KDL and laid out in KiCad.

```bash
# Check the circuit
stackup check PCB/v1.x/stackup/board.kdl

# Export the purchasing BOM
stackup bom PCB/v1.x/stackup/board.kdl --locked -o switchboard-bom.csv

# Simulate the switch (needs KiCad installed for its ngspice)
python3 scripts/spice/switchboard_sim.py

# Regenerate the JLCPCB board's fab files (DRC must be clean)
scripts/export_production.sh
```
