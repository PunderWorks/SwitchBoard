<h1 align="center">Switch Board</h1>

<p align="center">
  <img src="PCB/assets/SwitchBoard-v1.1-front.png" alt="Switch Board v1.1, front: WAGO lever terminals for power in (left) and out (right), the TO-220 P-channel MOSFET standing between them, the JST-XH switch header with B, S and G marked top left beside the gate resistors, zener and capacitor, the 2N7000 and its resistors top right, and the PunderWorks logo with SWITCH BOARD v1.1, 24V 10A MAX along the bottom" width="49%">
  <img src="PCB/assets/SwitchBoard-v1.1-rear.png" alt="Switch Board v1.1, back: the through-hole solder joints, the VIN, VOUT and GND copper pours with their stitching vias, and the two M3 mounting holes in opposite corners" width="49%">
</p>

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

One board, every part through-hole. Prices and stock checked 2026-12-06.

| Qty | Ref | Part | Manufacturer | MPN | DigiKey | Mouser | LCSC |
|---|---|---|---|---|---|---|---|
| 2 | J1, J2 | Lever terminal block, 2-pole, 3.5 mm, horizontal entry, 24-16 AWG | WAGO | 2601-1102 | [2946-2601-1102-ND](https://www.digikey.com/en/products/detail/wago-corporation/2601-1102/17122694) | [1089-2601-1102](https://www.mouser.com/ProductDetail/WAGO/2601-1102) | C7509568 |
| 1 | J3 | JST XH header, 3-pin, 2.5 mm, top entry | JST | B3B-XH-A(LF)(SN) | [455-2248-ND](https://www.digikey.com/en/products/detail/jst-sales-america-inc/B3B-XH-A/1651046) | [306-B3BXHALFSNP](https://www.mouser.com/ProductDetail/JST-Commercial/B3B-XH-ALFSN) | [C144394](https://www.lcsc.com/product-detail/C144394.html) |
| 1 | Q1 | P-channel MOSFET, -100 V, 10.1 mΩ, TO-220AB | Vishay Siliconix | SUP70101EL-GE3 | [SUP70101EL-GE3-ND](https://www.digikey.com/en/products/detail/vishay-siliconix/SUP70101EL-GE3/7622840) | [78-SUP70101EL-GE3](https://www.mouser.com/ProductDetail/Vishay-Semiconductors/SUP70101EL-GE3) | [C5932059](https://www.lcsc.com/product-detail/C5932059.html) |
| 1 | Q2 | N-channel MOSFET, 60 V, 200 mA, TO-92 | onsemi | 2N7000TA | [2N7000TACT-ND](https://www.digikey.com/en/products/detail/onsemi/2N7000TA/976605) | [512-2N7000TA](https://www.mouser.com/ProductDetail/onsemi/2N7000TA) | [C107290](https://www.lcsc.com/product-detail/C107290.html) |
| 1 | D1 | Zener diode, 15 V, 500 mW, DO-35 | onsemi | 1N5245BTR | [1N5245BFSCT-ND](https://www.digikey.com/en/products/detail/onsemi/1N5245BTR/977605) | [78-1N5245B](https://www.mouser.com/ProductDetail/Vishay-Semiconductors/1N5245B-TR) (Vishay 1N5245B-TR, same part) | [C258183](https://www.lcsc.com/product-detail/C258183.html) |
| 2 | R1, R2 | Resistor, 10 kΩ, 1 %, 1/4 W, metal film, axial (6.3 × 2.4 mm body) | Yageo | MFR-25FTE52-10K | [13-MFR-25FTE52-10KCT-ND](https://www.digikey.com/en/products/detail/yageo/MFR-25FTE52-10K/9139722) | [603-MFR-25FTE52-10K](https://www.mouser.com/ProductDetail/YAGEO/MFR-25FTE52-10K) | [C172967](https://www.lcsc.com/product-detail/C172967.html) |
| 2 | R3, R4 | Resistor, 100 kΩ, 1 %, 1/4 W, metal film, axial (6.3 × 2.4 mm body) | Yageo | MFR-25FTE52-100K | [13-MFR-25FTE52-100KCT-ND](https://www.digikey.com/en/products/detail/yageo/MFR-25FTE52-100K/9139714) | [603-MFR-25FTE52-100K](https://www.mouser.com/ProductDetail/YAGEO/MFR-25FTE52-100K) | [C172965](https://www.lcsc.com/product-detail/C172965.html) |
| 2 | C1, C2 | Capacitor, 100 nF, 50 V, X7R, radial MLCC, 2.5 mm lead spacing | Vishay BCcomponents | K104K15X7RF53L2 | [BC3324-ND](https://www.digikey.com/en/products/detail/vishay-beyschlag-draloric-bc-components/K104K15X7RF53L2/2820506) | [594-K104K15X7RF53L2](https://www.mouser.com/ProductDetail/Vishay-BC-Components/K104K15X7RF53L2) | [C1620173](https://www.lcsc.com/product-detail/C1620173.html) |

Stock on 2026-12-06:

- **DigiKey** has every part in stock (the JST header wasn't rechecked today, but it is a
  staple there). It's the one-stop order.
- **Mouser** has everything except the WAGO 2601-1102 (restock due 2026-12-11) and the B3B-XH-A
  (restock 2027-01-26).
- **LCSC** is out of the 100 kΩ MFR-25FTE52-100K and lists the WAGO only through JLCPCB; it has
  just 500 of the 1N5245BTR and 820 of the 2N7000TA.
- Any 1/4 W, 1 % metal-film resistor with a body no bigger than 6.3 × 2.5 mm fits R1-R4. Any
  100 nF, 50 V X7R radial capacitor with 2.5 mm lead spacing fits C1 and C2.
- The resistors, capacitors, zener and 2N7000 cost cents. Buy 10 of each as spares.

Not on the BOM: two M3 screws and standoffs for the mounting holes.

Mating parts for the switch lead (not on the board): a JST XHP-3 housing and SXH-001T-P0.6 crimp
contacts (22-28 AWG; JST XH datasheet), or a pre-crimped XH 3-pin lead.

There is no fuse on the board. It is meant to sit behind a blade fuse, which protects the wiring
and the board. There is no reverse-polarity protection either: if the input is wired backwards,
the MOSFET's body diode passes it straight to the load.

The BOM above matches `stackup bom PCB/v1.x/switchboard/stackup/board.kdl --locked`; regenerate
and compare it after any part change.

## Board

- 37.7 × 29.5 mm, two layers, two unplated M3 mounting holes on a diagonal (top left and bottom
  right), 3.6 mm in from each edge. The bottom one sits under J2, in the GND copper. Copper stays 3.5 mm clear of each hole's center, so a screw head or standoff can't
  short anything.
- Power goes in on the left (J1) and out on the right (J2). On both terminals +24 V is the
  top pole and GND the bottom one; + and − are marked on the top silkscreen, just above and
  below each terminal at its wire entry.
- **Everything routes on the bottom layer**, so a board milled without plated holes (on a Makera,
  for example) works with no jumpers, as long as every part is soldered on the bottom:
  - The 10 A path is three pours: VIN from J1+ down the left of Q1 to its source (bottom pin),
    VOUT from Q1's drain (middle pin) across to J2+, and GND from J1− to J2− along the bottom
    edge.
  - The control parts sit in a strip along the top edge, outside that loop. Q1's gate is its top
    pin, so it reaches them without crossing a pour; they take VIN from above J1 and GND from a
    strip up the right edge.
- The same pours are on the top layer too, so a plated board from a fab such as JLCPCB carries
  the current on both layers.
- The narrowest part of the power path is the VIN column beside Q1, about 3.5 mm wide over 4 mm.
- The mounting holes are KiCad *board-only* footprints, so they stay off the BOM and a Stackup
  sync leaves them alone.

## JLCPCB board (v1.1)

[`PCB/v1.x/switchboard-jlc/`](PCB/v1.x/switchboard-jlc) is a second layout of the same circuit,
for a plated two-layer board from JLCPCB. Parts are still all through-hole, fitted on the top
and hand-soldered. Its `.stackup_sch` points at `../switchboard/stackup/board.kdl`, so both
layouts sync from one circuit and the BOM above covers both.

- 39.8 × 31.6 mm, two layers, 1 oz copper. Two unplated M3 holes, top left and bottom right,
  each 3.65 mm in from both edges, with copper kept 3.5 mm from each center.
- Q1's source pin sits on the + row of both terminals, so each 10 A net runs straight across the
  board on both layers:
  - VIN: J1+ to Q1's source (bottom pin). The pour is 5 mm tall.
  - VOUT: Q1's drain (middle pin) to J2+. The pour is 5.4 mm tall.
  - GND: J1− to J2− along the bottom edge, 11 mm tall.
  Stitching vias (0.4 mm drill, tented) tie the two layers together.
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
- Silkscreen, all on the front: IN/OUT and +/− at the terminals, and B / S / G above J3's pins
  1-3 (BAT+, SW, GND).
- Signal traces are routed by hand. DRC is clean with every net connected.

### Ordering from JLCPCB

The fab files are in [`PCB/v1.x/switchboard-jlc/production/`](PCB/v1.x/switchboard-jlc/production),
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
- Size: 39.9 × 31.7 mm, as JLCPCB measures it with the outline's line width
- Thickness: 1.6 mm
- Outer copper: 1 oz
- Surface finish: lead-free HASL or ENIG
- Assembly: none
- Mark on PCB: "Remove Mark" if you don't want JLCPCB's order number printed on the board (the
  board has no spot reserved for it).

Buy the parts from the BOM above. On 2026-12-06 DigiKey had them all. Mouser was out of the
WAGO and the JST header. LCSC was out of the 100 kΩ resistor. Any 2N7000 in TO-92 fits Q2;
spread straight leads to the footprint's 2.54 mm pitch.

### First-board checks

1. Before fitting anything, check with a meter that VIN, VOUT and GND are not shorted to each
   other, from J1 and J2.
2. Fit the parts. Check orientation: D1's band (cathode) on the pad marked K; Q2's flat side as
   the silkscreen shows; Q1's metal tab toward J2.
3. Power from a current-limited bench supply at 12 V, with the switch open. The output stays at
   0 V, and the input draws under 1 µA.
4. Close the switch. The output rises to the input, and the input draws about 0.7 mA at 12 V
   (VIN / 20 kΩ plus VIN / 200 kΩ). Repeat at 25.2 V (about 1.4 mA).
5. Open the switch. The output falls within about 30 ms.
6. Plug in a charged 6S pack with the switch open. The output stays off (C1 holds Q1's gate).
7. Load to 10 A and let it settle. Q1 should run about 65 °C above ambient, and the voltage drop
   from J1+ to J2+ should be about 0.1 V.

## Repository layout

| Path | Contents |
|---|---|
| [`PCB/v1.x/switchboard/`](PCB/v1.x/switchboard) | Stackup circuit design (`stackup/`), KiCad layout (milled board), and datasheets |
| [`PCB/v1.x/switchboard-jlc/`](PCB/v1.x/switchboard-jlc) | KiCad layout of the same circuit for a plated JLCPCB board |
| [`PCB/libraries/`](PCB/libraries) | Footprints shared by every board version (the PunderWorks logo) |
| [`scripts/spice/`](scripts/spice) | ngspice simulation of the switch |
| [`scripts/export_production.sh`](scripts/export_production.sh) | Regenerates the JLCPCB board's `production/` files |
| [`scripts/make_logo_footprint.py`](scripts/make_logo_footprint.py) | Turns the logo PNG into its silkscreen footprint |

## Development

The circuit is written in Stackup KDL and laid out in KiCad.

```bash
# Check the circuit
stackup check PCB/v1.x/switchboard/stackup/board.kdl

# Export the purchasing BOM
stackup bom PCB/v1.x/switchboard/stackup/board.kdl --locked -o switchboard-bom.csv

# Simulate the switch (needs KiCad installed for its ngspice)
python3 scripts/spice/switchboard_sim.py

# Regenerate the JLCPCB board's fab files (DRC must be clean)
scripts/export_production.sh
```
