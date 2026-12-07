#!/usr/bin/env python3
"""SPICE checks for the Switch Board high-side P-channel switch (PCB/v1.x/stackup/board.kdl).

The circuit: VIN on Q1's source; R_GS, D_Z (15 V) and C_GS (100 nF) from gate to source; R_SER from
Q1's gate to Q2's drain. The remote switch connects VIN (J3.1) to SW (J3.2); R_SWS / R_SWPD halve SW
onto Q2's gate, filtered by C_SW. Q1's drain feeds the load and U_LED (7805), whose input
capacitor C_IN sits on VOUT; U_LED and the switch LED are modeled as a resistor drawing about
30 mA at 25 V.

    python3 scripts/spice/switchboard_sim.py                   # every scenario, exit 1 on failure
    python3 scripts/spice/switchboard_sim.py --scenario insert
    python3 scripts/spice/switchboard_sim.py --no-cgs           # the design without C_GS

Scenarios:
  insert  battery plugged in with the switch open: the output must stay off
  on      switch closed at 12-25.2 V with a 10 A load: fully on, VGS inside its limits
  off     switch opened with a 10 A load: the output turns off, and how long Q1 is in its linear region
  inrush  switch closed into a capacitive load: peak current against the FET's pulsed rating

Models are generic: a Level-1 PMOS fitted to the SUP70101EL's RDS(on) and capacitances, a fitted
zener. Keeping it in sync: the netlist mirrors board.kdl by hand, so update VALUES and netlist()
whenever those values or that topology change.
"""
import argparse
import sys

from ngspice_harness import NgSpice, first_above, report, value_at
from spice_lib import corners, peak, press, pwl, ramp, run_matrix, switch_model

# ---- Component values (keep in sync with board.kdl) ---------------------------------------------
VALUES = dict(R_GS="10k", R_SER="10k", C_GS="100n", R_SWS="100k", R_SWPD="100k", C_SW="100n", C_IN="470n")
# U_LED (MC7805C) quiescent current 6.5 mA max (MC7800 p. 1, p. 3) plus up to 24 mA into the LED.
# A resistor stands in for it: 25.2 V / 820 Ω = 31 mA. Nothing here depends on its exact shape.
R_LED_LOAD = "820"

# ---- Limits, with their datasheet source --------------------------------------------------------
# SUP70101EL (Vishay 77632 Rev. A): VGS(th) -1.5 to -2.5 V (p. 2); VGS abs max ±20 V (p. 1);
# RDS(on) 10.1 mΩ max at -10 V (p. 2); Ciss 7000 pF, Crss 170 pF typ at VDS -50 V (p. 2);
# IDM -240 A for 100 µs (p. 1).
VTH = (1.5, 2.5)
# 2N7000 (onsemi "2N7000, 2N7002, NDS7002A", p. 2): VGS(th) 0.8-3.0 V; RDS(on) 5 Ω max at VGS 10 V.
VTH_Q2 = (0.8, 3.0)
VGS_ABS_MAX = 20.0
IDM = 240.0
# 1N5245B (onsemi 1N5221B-1N5252B, DO-35): VZ 14.25-15.75 V at 8.5 mA (p. 2).
VZ_MIN = 14.25
# FLEX 24 V is a 6S Li-ion pack: 25.2 V full, 21.6 V nominal. 12 V is a deep-discharge margin.
VIN_CORNERS = (12.0, 18.0, 21.6, 25.2)
LOAD_A = 10.0             # slip-ring rating, the design maximum
MAX_DROP_V = 0.25         # VIN - VOUT at 10 A, fully on (RDS(on) 10-15 mΩ hot gives 0.1-0.15 V)
MAX_OFF_LEAK_V = 1.0      # VOUT while the switch is open
MAX_OFF_VGS = 1.0         # |VGS| while off; must stay well under the 1.5 V minimum threshold
MAX_TURN_ON_MS = 20.0
MAX_TURN_OFF_MS = 100.0
MAX_OFF_EDGE_MS = 5.0   # VOUT 90 % to 10 %: the time Q1 spends in its linear region

# Battery and wiring: a 6S pack and a short harness. Generic estimates, not measured.
R_SRC = "30m"
L_SRC = "1u"


def netlist(vin, rise="1u", vth=2.5, vth2=2.5, cgd="170p", switch="PWL(0 0 10 0)", load_ohm=None,
            cload="0", tstop="20m", tstep="1u", ic="", c_gs=True):
    v = VALUES
    cext = f"Cgsx gate vin {v['C_GS']}" if c_gs else "* C_GS removed"
    rl = load_ohm if load_ohm is not None else vin / LOAD_A
    cl = f"Cload vload 0 {cload}" if cload != "0" else "* no load capacitor"
    return f"""* switchboard high-side switch
.model PFET PMOS(LEVEL=1 VTO={-vth} KP=13 LAMBDA=0.001)
.model DBODY D(IS=1e-9 N=1.5 RS=2m)
.model DZ15 D(IS=1e-12 N=1 BV=15 IBV=8.5m RS=16)
.model NFET NMOS(LEVEL=1 VTO={vth2} KP=0.03 LAMBDA=0.01)
{switch_model('SWM', ron=0.5)}
Vbat vbat 0 {ramp(vin, rise)}
Rsrc vbat vsrc {R_SRC}
Lsrc vsrc vin {L_SRC}
Mq vout gate vin vin PFET W=1 L=1
Cgs gate vin 6.8n
Cgd gate vout {cgd}
Dbody vout vin DBODY
Rgs gate vin {v['R_GS']}
{cext}
Dz gate vin DZ15
Rser gate gp {v['R_SER']}
Mq2 gp ng 0 0 NFET W=1 L=1
Cq2 ng 0 30p
Ssw vin sw swc 0 SWM
Rsws sw ng {v['R_SWS']}
Rswpd ng 0 {v['R_SWPD']}
Csw ng 0 {v['C_SW']}
Vswc swc 0 {switch}
Cin vout 0 {v['C_IN']}
Rledload vout 0 {R_LED_LOAD}
Rsense vout vload 1m
Rload vload 0 {rl}
{cl}
{ic}
.tran {tstep} {tstop} uic
.end
"""


NODES = ["vin", "gate", "vout", "vload", "ng"]


def current(tr, i):
    return (tr["vout"][i] - tr["vload"][i]) / 1e-3


def insertion(sim, c_gs):
    """Battery plugged in, switch open: Cgd must not pull the gate low enough to turn Q1 on."""
    def build(vin, rise, cgd):
        return netlist(vin, rise=rise, vth=VTH[0], cgd=cgd, tstop="5m", c_gs=c_gs)

    def check(tr, c):
        vout = peak(tr.time, tr["vout"])
        vgs = max(v - g for v, g in zip(tr["vin"], tr["gate"]))
        ok = vout < MAX_OFF_LEAK_V and vgs < MAX_OFF_VGS
        return ok, f"VOUT peak {vout:.3f} V, |VGS| peak {vgs:.3f} V"
    # Crss is 170 pF at VDS -50 V but rises to about 3 nF near 0 V (p. 3, Capacitance), which is
    # where it sits as the battery goes in. 1 nF is a realistic average over 0-25 V; 3.3 nF the worst.
    return run_matrix(sim, "insert", build,
                      corners(vin=(12.0, 25.2), rise=("10u", "100u", "1m"), cgd=("170p", "1n", "3.3n")),
                      NODES, check)


def turn_on(sim, c_gs):
    """Switch closed at 1 ms with a 10 A load: fully on, VGS inside the zener and abs-max limits."""
    def build(vin, vth, vth2):
        return netlist(vin, vth=vth, vth2=vth2, switch=press(1e-3, 1.0), tstop="40m", tstep="5u",
                       c_gs=c_gs)

    def check(tr, c):
        t_on = first_above(tr.time, tr["vout"], 0.9 * c["vin"], after=1e-3)
        end = tr.time[-1]
        vgs = value_at(tr.time, tr["vin"], end) - value_at(tr.time, tr["gate"], end)
        vgs_peak = max(v - g for v, g in zip(tr["vin"], tr["gate"]))
        drop = value_at(tr.time, tr["vin"], end) - value_at(tr.time, tr["vout"], end)
        if t_on is None:
            return False, "never turned on"
        ms = (t_on - 1e-3) * 1e3
        ok = (ms <= MAX_TURN_ON_MS and drop <= MAX_DROP_V and vgs_peak < VZ_MIN
              and vgs_peak < VGS_ABS_MAX)
        return ok, f"on in {ms:.1f} ms, VGS {vgs:.2f} V (peak {vgs_peak:.2f}), drop {drop * 1e3:.0f} mV"
    return run_matrix(sim, "on", build, corners(vin=VIN_CORNERS, vth=VTH, vth2=VTH_Q2), NODES, check)


def turn_off(sim, c_gs):
    """Switch opened at 1 ms with a 10 A load: the output turns off, with a short linear-region edge."""
    def build(vin, vth, vth2):
        sw = pwl((0, 1), (1e-3, 1), (1.0001e-3, 0), (10, 0))
        ic = (f".ic v(gate)={vin / 2} v(vout)={vin} v(vin)={vin} v(ng)={vin / 2} v(sw)={vin}"
              f" v(gp)=0")
        return netlist(vin, vth=vth, vth2=vth2, switch=sw, rise="1n", tstop="150m", tstep="10u",
                       ic=ic, c_gs=c_gs)

    def check(tr, c):
        hi = next((t for t, v in zip(tr.time, tr["vout"]) if t > 1e-3 and v < 0.9 * c["vin"]), None)
        lo = next((t for t, v in zip(tr.time, tr["vout"]) if t > 1e-3 and v < 0.1 * c["vin"]), None)
        if lo is None or hi is None:
            return False, "never turned off"
        delay, edge = (lo - 1e-3) * 1e3, (lo - hi) * 1e3
        ok = delay <= MAX_TURN_OFF_MS and edge <= MAX_OFF_EDGE_MS
        return ok, f"off after {delay:.1f} ms, 90-10 % edge {edge:.2f} ms"
    return run_matrix(sim, "off", build, corners(vin=(12.0, 25.2), vth=VTH, vth2=VTH_Q2), NODES,
                      check)


def inrush(sim, c_gs):
    """Switch closed into a load capacitor: peak current against IDM (240 A, 100 µs)."""
    def build(vin, cload):
        return netlist(vin, vth=VTH[0], vth2=VTH_Q2[0], switch=press(1e-3, 1.0), cload=cload,
                       tstop="20m", tstep="1u", c_gs=c_gs)

    def check(tr, c):
        ipk = max(current(tr, i) for i in range(len(tr.time)))
        return ipk < IDM, f"peak {ipk:.0f} A"
    return run_matrix(sim, "inrush", build,
                      corners(vin=(25.2,), cload=("100u", "470u", "1000u")), NODES, check)


SCENARIOS = {"insert": insertion, "on": turn_on, "off": turn_off, "inrush": inrush}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--scenario", choices=[*SCENARIOS, "all"], default="all")
    parser.add_argument("--no-cgs", action="store_true",
                        help="remove C_GS to show the insertion glitch it prevents")
    args = parser.parse_args(argv)
    sim = NgSpice()
    names = SCENARIOS if args.scenario == "all" else [args.scenario]
    rows = [row for n in names for row in SCENARIOS[n](sim, not args.no_cgs)]
    return report(rows)


if __name__ == "__main__":
    sys.exit(main())
