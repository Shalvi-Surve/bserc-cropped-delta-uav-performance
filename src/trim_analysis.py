"""Trim relationship calculations."""
import numpy as np
from .aerodynamic_model import coefficients

def elevator_for_zero_moment(alpha_rad, p):
    if abs(p.cm_elevator_per_rad) < 1e-12:
        raise ValueError("Pitch moment control derivative cannot be zero.")
    return -(p.cm0 + p.cm_alpha_per_rad * alpha_rad) / p.cm_elevator_per_rad

def trim_curve(alpha_deg, p):
    alpha_rad = np.radians(alpha_deg)
    elevator_rad = elevator_for_zero_moment(alpha_rad, p)
    cl, cd, cm = coefficients(alpha_rad, elevator_rad, p)
    return {
        "alpha_deg": alpha_deg,
        "elevator_trim_deg": np.degrees(elevator_rad),
        "cl_trim_model": cl, "cd_trim_model": cd, "cm_residual": cm,
        "within_elevator_limit": abs(np.degrees(elevator_rad)) <= p.elevator_limit_deg
    }
