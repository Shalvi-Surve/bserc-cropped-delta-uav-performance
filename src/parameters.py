"""Centralized model parameters and configuration."""
from dataclasses import dataclass

@dataclass
class AircraftParameters:
    root_chord_m: float = 0.9
    tip_chord_m: float = 0.15
    span_m: float = 1.5
    oswald_efficiency: float = 0.89
    cd0: float = 0.03
    cm0: float = 0.01
    cl_alpha_per_rad: float = 2.92
    cl_elevator_per_rad: float = 0.265
    cm_alpha_per_rad: float = -0.292
    cm_elevator_per_rad: float = -0.4
    mass_kg: float = 3.5
    rho_kg_m3: float = 1.225
    gravity_m_s2: float = 10.0
    alpha_min_deg: float = 0.0
    alpha_max_deg: float = 12.0
    alpha_step_deg: float = 0.5
    elevator_limit_deg: float = 25.0

    @property
    def wing_area_m2(self):
        return self.span_m * (self.root_chord_m + self.tip_chord_m) / 2

    @property
    def aspect_ratio(self):
        return self.span_m**2 / self.wing_area_m2

    @property
    def weight_n(self):
        return self.mass_kg * self.gravity_m_s2
