"""Command-line pipeline for the baseline analysis."""
from pathlib import Path
import pandas as pd
from .parameters import AircraftParameters
from .thrust_analysis import performance_sweep
from .visualization import save_sweep_plots

ROOT=Path(__file__).resolve().parents[1]
def run():
    p=AircraftParameters()
    df=performance_sweep(p)
    data=ROOT/"results"/"generated_data"; tables=ROOT/"results"/"tables"; plots=ROOT/"results"/"plots"
    for d in (data,tables,plots): d.mkdir(parents=True,exist_ok=True)
    df.to_csv(data/"performance_sweep.csv",index=False)
    df.to_csv(tables/"performance_table.csv",index=False)
    save_sweep_plots(df,plots)
    print(f"Generated {len(df)} sweep rows. Outputs: {ROOT/'results'}")
if __name__=="__main__":
    run()
