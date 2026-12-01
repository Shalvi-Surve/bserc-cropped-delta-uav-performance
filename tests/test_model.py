import numpy as np
from src.parameters import AircraftParameters
from src.aerodynamic_model import coefficients
from src.trim_analysis import elevator_for_zero_moment
from src.thrust_analysis import performance_sweep

def test_geometry_positive():
    p=AircraftParameters()
    assert p.wing_area_m2>0
    assert p.aspect_ratio>0

def test_zero_moment_trim_equation():
    p=AircraftParameters()
    a=np.radians(5)
    e=elevator_for_zero_moment(a,p)
    _,_,cm=coefficients(a,e,p)
    assert abs(cm)<1e-10

def test_sweep_shape_and_positive_drag():
    p=AircraftParameters()
    df=performance_sweep(p)
    assert len(df)>10
    assert (df.cd>0).all()

def test_level_flight_points_have_positive_speed():
    df=performance_sweep(AircraftParameters())
    valid=df[df.level_flight_feasible]
    assert len(valid)>0
    assert (valid.speed_m_s>0).all()
