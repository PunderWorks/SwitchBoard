#!/usr/bin/env python3
"""SPICE checks for the Switch Board high-side P-channel switch (PCB/v1.x/switchboard/stackup/board.kdl).

The circuit: VIN on Q1's source; R_GS from gate to source; R_SER from gate to the switch connector;
the switch shorts that pin to GND; D_Z (15 V) and C_GS (100 nF) sit from gate to source; Q1's
drain feeds the load.

    python3 scripts/spice/switchboard_sim.py                   # every scenario, exit 1 on failure
    python3 scripts/spice/switchboard_sim.py --scenario insert
    python3 scripts/spice/switchboard_sim.py --no-cgs           # the design without C_GS

Scenarios:
  insert  battery plugged in with the switch open: the output must stay off
  on      switch closed at 12-25.2 V with a 10 A load: fully on, VGS inside its limits
  off     switch opened with a 10 A load: the output turns off, and how long it takes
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
VALUES = dict(R_GS="10k", R_SER="10k", C_GS="100n")

# ---- Limits, with their datasheet source --------------------------------------------------------
# SUP70101EL (Vishay 77632 Rev. A): VGS(th) -1.5 to -2.5 V (p. 2); VGS abs max ±20 V (p. 1);
# RDS(on) 10.1 mΩ max at -10 V (p. 2); Ciss 7000 pF, Crss 170 pF typ at VDS -50 V (p. 2);
# IDM -240 A for 100 µs (p. 1).
VTH = (1.5, 2.5)
VGS_ABS_MAX = 20.0
IDM = 240.0
# MMSZ5245B (onsemi MMSZ5221B series): VZ 14.25-15.75 V at 8.5 mA (p. 3).
VZ_MIN = 14.25
# FLEX 24 V is a 6S Li-ion pack: 25.2 V full, 21.6 V nominal. 12 V is a deep-discharge margin.
VIN_CORNERS = (12.0, 18.0, 21.6, 25.2)
LOAD_A = 10.0             # slip-ring rating, the design maximum
MAX_DROP_V = 0.25         # VIN - VOUT at 10 A, fully on (RDS(on) 10-15 mΩ hot gives 0.1-0.15 V)
MAX_OFF_LEAK_V = 1.0      # VOUT while the switch is open
MAX_OFF_VGS = 1.0         # |VGS| while off; must stay well under the 1.5 V minimum threshold
MAX_TURN_ON_MS = 5.0
MAX_TURN_OFF_MS = 10.0

# Battery and wiring: a 6S pack and a short harness. Generic estimates, not measured.
R_SRC = "30m"
L_SRC = "1u"


def netlist(vin, rise="1u", vth=2.5, cgd="170p", switch="PWL(0 0 10 0)", load_ohm=None,
            cload="0", tstop="20m", tstep="1u", ic="", c_gs=True):
    v = VALUES
    cext = f"Cgsx gate vin {v['C_GS']}" if c_gs else "* C_GS removed"
    rl = load_ohm if load_ohm is not None else vin / LOAD_A
    cl = f"Cload vload 0 {cload}" if cload != "0" else "* no load capacitor"
    return f"""* switchboard high-side switch
.model PFET PMOS(LEVEL=1 VTO={-vth} KP=13 LAMBDA=0.001)
.model DBODY D(IS=1e-9 N=1.5 RS=2m)
.model DZ15 D(IS=1e-12 N=1 BV=15 IBV=8.5m RS=16)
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
Rser gate sw {v['R_SER']}
Ssw sw 0 swc 0 SWM
Vswc swc 0 {switch}
Rsense vout vload 1m
Rload vload 0 {rl}
{cl}
{ic}
.tran {tstep} {tstop} uic
.end
"""


NODES = ["vin", "gate", "vout", "vload"]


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
    def build(vin, vth):
        return netlist(vin, vth=vth, switch=press(1e-3, 1.0), tstop="10m", c_gs=c_gs)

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
        return ok, f"on in {ms * 1e3:.0f} µs, VGS {vgs:.2f} V (peak {vgs_peak:.2f}), drop {drop * 1e3:.0f} mV"
    return run_matrix(sim, "on", build, corners(vin=VIN_CORNERS, vth=VTH), NODES, check)


def turn_off(sim, c_gs):
    """Switch opened at 1 ms with a 10 A load: the output collapses."""
    def build(vin, vth):
        sw = pwl((0, 1), (1e-3, 1), (1.0001e-3, 0), (10, 0))
        ic = f".ic v(gate)={vin / 2} v(vout)={vin} v(vin)={vin}"
        return netlist(vin, vth=vth, switch=sw, rise="1n", tstop="20m", ic=ic, c_gs=c_gs)

    def check(tr, c):
        t_off = next((t for t, v in zip(tr.time, tr["vout"]) if t > 1e-3 and v < 0.1 * c["vin"]),
                     None)
        if t_off is None:
            return False, "never turned off"
        ms = (t_off - 1e-3) * 1e3
        return ms <= MAX_TURN_OFF_MS, f"off in {ms * 1e3:.0f} µs"
    return run_matrix(sim, "off", build, corners(vin=(12.0, 25.2), vth=VTH), NODES, check)


def inrush(sim, c_gs):
    """Switch closed into a load capacitor: peak current against IDM (240 A, 100 µs)."""
    def build(vin, cload):
        return netlist(vin, vth=VTH[0], switch=press(1e-3, 1.0), cload=cload, tstop="10m",
                       tstep="0.2u", c_gs=c_gs)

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
