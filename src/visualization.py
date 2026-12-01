"""Plotting helpers for exported static figures."""
from pathlib import Path
import matplotlib.pyplot as plt

def save_sweep_plots(df, output_dir):
    output_dir=Path(output_dir); output_dir.mkdir(parents=True,exist_ok=True)
    series=[
        ("cl","Lift coefficient","CL"),
        ("cd","Drag coefficient","CD"),
        ("elevator_trim_deg","Elevator trim (deg)","Elevator (deg)"),
        ("speed_m_s","Level-flight speed (m/s)","Speed (m/s)"),
        ("thrust_required_n","Thrust required (N)","Thrust (N)"),
        ("power_required_w","Power required (W)","Power (W)"),
        ("cl_cd","Lift-to-drag ratio","CL/CD"),
        ("cl32_cd","CL^(3/2)/CD metric","CL^(3/2)/CD"),
    ]
    for key,title,ylabel in series:
        fig,ax=plt.subplots(figsize=(8,4.8))
        ax.plot(df["alpha_deg"],df[key],marker="o",linewidth=2)
        ax.set_title(title); ax.set_xlabel("Angle of attack (deg)"); ax.set_ylabel(ylabel)
        ax.grid(True,alpha=.3); fig.tight_layout()
        fig.savefig(output_dir/f"{key}.png",dpi=160); plt.close(fig)
