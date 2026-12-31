#!/usr/bin/env python3
"""Numerical companion to the abrupt Si p–n junction slide.
Uses the same rounded 300 K constants and doping as Semiconductor-Devices.html.
All semiconductor densities are cm^-3; widths are cm unless labeled um.
This is an analytic depletion approximation, not TCAD or device measurements.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from math import log, sqrt, isfinite
from pathlib import Path
import argparse, csv, json

Q = 1.602e-19          # C (rounded consistent with interactive deck)
EPS0 = 8.854e-14      # F/cm
EPS_SI = 11.7 * EPS0  # F/cm
VT = 0.025852          # kT/q in V, 300 K
NI = 1e10              # cm^-3, illustrative 300 K assumption
NA = 1e16              # cm^-3 (p region)
ND = 4e16              # cm^-3 (n region)

@dataclass(frozen=True)
class Result:
    bias_v: float
    built_in_v: float
    depletion_voltage_v: float
    total_width_um: float
    p_width_um: float
    n_width_um: float
    p_charge_c_cm2: float
    n_charge_c_cm2: float
    peak_field_v_cm: float
    junction_capacitance_f_cm2: float
    integrated_field_drop_v: float

def compute(bias_v: float=0.0, na: float=NA, nd: float=ND, ni: float=NI) -> Result:
    """Compute analytic abrupt-junction results for V_a < V_bi.
    Convention: positive V_a is forward bias. A one-sided peak field magnitude
    is reported; the built-in electric field points from the n-side to p-side.
    Assumptions: planar junction, uniform fully ionized nondegenerate doping,
    thermal equilibrium intrinsic density at 300 K, no breakdown or injection,
    abrupt depletion, no series resistance, no geometry or fringing effects.
    Near flat-band or large forward injection the approximation breaks down;
    very strong reverse bias may trigger breakdown outside this model.
    """
    if not all(isfinite(x) for x in (bias_v, na, nd, ni)):
        raise ValueError("All inputs must be finite")
    if not (1e13 <= na <= 1e18 and 1e13 <= nd <= 1e18 and 0 < ni < min(na,nd)):
        raise ValueError("Use positive nondegenerate illustrative doping 1e13–1e18 cm^-3 and ni lower than both")
    vbi=VT*log(na*nd/(ni*ni))
    psi=vbi-bias_v
    if psi <= 0:
        raise ValueError("V_a must be below V_bi; depletion approximation is invalid at/above flat band")
    width=sqrt(2*EPS_SI/Q*(1/na+1/nd)*psi)
    xp=nd/(na+nd)*width
    xn=na/(na+nd)*width
    qp=-Q*na*xp; qn=Q*nd*xn
    emax=qn/EPS_SI
    cj=EPS_SI/width
    drop=0.5*emax*width
    return Result(bias_v,vbi,psi,width*1e4,xp*1e4,xn*1e4,qp,qn,emax,cj,drop)

def write_sweep(out:Path, step:float=0.05)->None:
    """Produce CSV and JSON across the actual slide's default slider domain."""
    out.mkdir(parents=True,exist_ok=True)
    values=[round(-2+i*step,12) for i in range(round(2.55/step)+1)]
    if abs(values[-1]-.55)>1e-9: raise ValueError("Step must divide 2.55 exactly")
    rows=[asdict(compute(v)) for v in values]
    with (out/'pn_sweep.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    payload={"model":"abrupt Si p–n junction, analytic depletion approximation",
      "source":"https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/",
      "input":{"temperature_K":300,"na_cm3":NA,"nd_cm3":ND,"ni_cm3":NI,"eps_si_f_cm":EPS_SI,"thermal_voltage_v":VT},
      "zero_bias":asdict(compute()),"samples":rows,"caveat":"Analytic teaching model; not measurement, not TCAD. Assumptions and bias limitations in source."}
    (out/'pn_sweep.json').write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--bias',type=float,default=0.0)
    ap.add_argument('--na',type=float,default=NA)
    ap.add_argument('--nd',type=float,default=ND)
    ap.add_argument('--sweep',type=Path,help='Write reproducible default sweep CSV and JSON')
    a=ap.parse_args()
    if a.sweep:write_sweep(a.sweep)
    print(json.dumps(asdict(compute(a.bias,a.na,a.nd)),indent=2))
if __name__=='__main__':main()
