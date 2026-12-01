"""Steady-level-flight drag/thrust-required estimates."""
import numpy as np
import pandas as pd
from .aerodynamic_model import coefficients

def performance_sweep(p):
    angles=np.arange(p.alpha_min_deg, p.alpha_max_deg + p.alpha_step_deg/2, p.alpha_step_deg)
    rows=[]
    for alpha_deg in angles:
        a=np.radians(alpha_deg)
        # Mathematical zero-moment trim relationship; not a validation of aircraft trim.
        if abs(p.cm_elevator_per_rad) < 1e-12:
            raise ValueError("Pitch moment control derivative cannot be zero.")
        e=-(p.cm0+p.cm_alpha_per_rad*a)/p.cm_elevator_per_rad
        cl, cd, cm=coefficients(a,e,p)
        elevator_deg=np.degrees(e)
        within_limit=abs(elevator_deg) <= p.elevator_limit_deg
        if cl <= 0:
            rows.append(dict(alpha_deg=alpha_deg,elevator_trim_deg=elevator_deg,
                cl=cl,cd=cd,cm_residual=cm,within_elevator_limit=within_limit,
                speed_m_s=np.nan,lift_n=np.nan,drag_n=np.nan,thrust_required_n=np.nan,
                power_required_w=np.nan,cl_cd=np.nan,cl32_cd=np.nan,level_flight_feasible=False))
            continue
        speed=np.sqrt(2*p.weight_n/(p.rho_kg_m3*p.wing_area_m2*cl))
        q=.5*p.rho_kg_m3*speed**2
        lift=q*p.wing_area_m2*cl
        drag=q*p.wing_area_m2*cd
        rows.append(dict(alpha_deg=alpha_deg,elevator_trim_deg=elevator_deg,
            cl=cl,cd=cd,cm_residual=cm,within_elevator_limit=within_limit,
            speed_m_s=speed,lift_n=lift,drag_n=drag,thrust_required_n=drag,
            power_required_w=drag*speed,cl_cd=cl/cd,cl32_cd=cl**1.5/cd,
            level_flight_feasible=True))
    return pd.DataFrame(rows)
