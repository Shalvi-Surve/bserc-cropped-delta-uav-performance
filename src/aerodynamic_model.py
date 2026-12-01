"""Simplified aerodynamic coefficient model; assumptions are explicit."""
import numpy as np

def coefficients(alpha_rad, elevator_rad, p):
    cl = p.cl_alpha_per_rad * alpha_rad + p.cl_elevator_per_rad * elevator_rad
    cm = p.cm0 + p.cm_alpha_per_rad * alpha_rad + p.cm_elevator_per_rad * elevator_rad
    cd = p.cd0 + cl**2 / (np.pi * p.aspect_ratio * p.oswald_efficiency)
    return cl, cd, cm

def dynamic_pressure(speed_m_s, p):
    return 0.5 * p.rho_kg_m3 * np.asarray(speed_m_s)**2

def forces(speed_m_s, alpha_rad, elevator_rad, p):
    q = dynamic_pressure(speed_m_s, p)
    cl, cd, cm = coefficients(alpha_rad, elevator_rad, p)
    lift = q * p.wing_area_m2 * cl
    drag = q * p.wing_area_m2 * cd
    return lift, drag, cl, cd, cm
