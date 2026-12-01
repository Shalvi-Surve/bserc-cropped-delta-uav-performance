
import streamlit as st
import numpy as np, pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from src.parameters import AircraftParameters
from src.thrust_analysis import performance_sweep

st.set_page_config(page_title="Cropped Delta UAV | AeroLab", page_icon="✈️", layout="wide")
st.markdown("""
<style>
.stApp {background: radial-gradient(circle at 12% 5%, #14243a 0%, #08111d 45%, #050b13 100%); color:#e6eef8;}
[data-testid="stSidebar"] {background:#0b1725;border-right:1px solid #20364d}
.block-container {padding-top:1.4rem;max-width:1500px}
h1,h2,h3 {color:#eaf4ff}
.kpi {background:linear-gradient(135deg,#142b40,#0d1b2b);border:1px solid #28465f;padding:17px 20px;border-radius:14px}
.kpi small {color:#9db5c9;font-size:12px;text-transform:uppercase;letter-spacing:1px}
.kpi h2 {margin:5px 0 0;color:#63d4ff}
.section {border:1px solid #20364d;background:#0b1725;padding:18px;border-radius:14px}
.muted {color:#9eb4c8}
hr {border-color:#23394e}
</style>""", unsafe_allow_html=True)

def chart(fig, height=420):
    fig.update_layout(template="plotly_dark",height=height,paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=35,r=20,t=50,b=40),font=dict(color="#cbd9e6"),legend=dict(orientation="h",y=-.18))
    fig.update_xaxes(gridcolor="#23394e",zerolinecolor="#23394e")
    fig.update_yaxes(gridcolor="#23394e",zerolinecolor="#23394e")
    st.plotly_chart(fig,use_container_width=True)

def kpi(label,value,unit=""):
    st.markdown(f'<div class="kpi"><small>{label}</small><h2>{value} <span style="font-size:14px">{unit}</span></h2></div>',unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ✈️ AEROLAB")
    st.caption("CROPPED DELTA UAV • PERFORMANCE STUDY")
    page=st.radio("NAVIGATION",["Mission Overview","Aircraft Configuration","Theory & Methodology","Trim & Controls","Performance Analysis","Design Exploration","Data & Assumptions"])
    st.divider()
    st.markdown("### Model configuration")
    mass=st.slider("Aircraft mass (kg)",1.0,8.0,3.5,.1)
    rho=st.slider("Air density (kg/m³)",.8,1.3,1.225,.005)
    span=st.slider("Wing span (m)",1.0,2.5,1.5,.05)
    root=st.slider("Root chord (m)",.4,1.4,.9,.05)
    tip=st.slider("Tip chord (m)",.05,.5,.15,.01)
    cd0=st.slider("Zero-lift drag coefficient",.01,.08,.03,.005)
    e=st.slider("Oswald efficiency",.65,.98,.89,.01)
    alpha_max=st.slider("Sweep max AoA (deg)",4.,18.,12.,.5)

p=AircraftParameters(mass_kg=mass,rho_kg_m3=rho,span_m=span,root_chord_m=root,tip_chord_m=tip,cd0=cd0,oswald_efficiency=e,alpha_max_deg=alpha_max)
df=performance_sweep(p)
valid=df[df.level_flight_feasible].copy()
best=valid.loc[valid.power_required_w.idxmin()] if len(valid) else None
st.markdown("<div style='display:flex;justify-content:space-between;align-items:center'><div><span style='color:#63d4ff;font-weight:700;letter-spacing:2px'>AEROSPACE PERFORMANCE LAB</span><h1 style='margin:0'>Cropped Delta Wing UAV</h1><span class='muted'>Trim • Thrust required • Power required • Parametric analysis</span></div><div style='text-align:right;color:#63d4ff;font-size:42px'>✈</div></div>",unsafe_allow_html=True)
st.divider()

if page=="Mission Overview":
    st.markdown("## Research brief")
    st.markdown("""<div class='section'><h3>Problem statement</h3>
    <p>A UAV design requires an understanding of how aerodynamic operating conditions and control inputs influence trim, lift, drag, speed, thrust and power demand. These quantities are interconnected, making it difficult to identify efficient operating points from isolated calculations.</p>
    <h3>Proposed solution</h3><p>This project builds a parameter-driven computational analysis tool for a cropped-delta-wing aircraft. A simplified aerodynamic model estimates lift and pitching-moment coefficients, applies a drag polar, computes a mathematical elevator trim condition and derives steady-level-flight speed, thrust-required and power-required estimates over an angle-of-attack sweep.</p></div>""",unsafe_allow_html=True)
    c=st.columns(4)
    with c[0]: kpi("Wing area",f"{p.wing_area_m2:.3f}","m²")
    with c[1]: kpi("Aspect ratio",f"{p.aspect_ratio:.2f}")
    with c[2]: kpi("Weight",f"{p.weight_n:.2f}","N")
    with c[3]: kpi("AoA points",str(len(df)))
    st.markdown("### Analysis workflow")
    st.markdown("**Geometry & parameters → aerodynamic coefficients → mathematical trim → level-flight equilibrium → drag / thrust → power & performance plots**")
    st.markdown("### What this tool is designed to answer")
    st.markdown("- How do lift and drag coefficients change with angle of attack?\n- What elevator deflection is predicted by the linear pitching-moment relation?\n- What speed is required to support the selected aircraft weight?\n- How do drag, thrust and power required vary across the sweep?\n- Which modelled AoA point has the lowest power requirement?")
    st.info("This is an educational, simplified analytical model. It is not flight-test validated and does not model nonlinear stall, propeller performance, stability dynamics, structural limits or full trim feasibility.")
    if len(valid):
        st.markdown("### Modelled minimum-power point")
        cols=st.columns(4)
        with cols[0]: kpi("AoA",f"{best.alpha_deg:.1f}","deg")
        with cols[1]: kpi("Speed",f"{best.speed_m_s:.2f}","m/s")
        with cols[2]: kpi("Thrust",f"{best.thrust_required_n:.2f}","N")
        with cols[3]: kpi("Power",f"{best.power_required_w:.2f}","W")

elif page=="Aircraft Configuration":
    st.markdown("## Aircraft geometry & configuration")
    st.caption("Planform visualization is schematic and based on the selected trapezoidal wing dimensions.")
    fig=go.Figure()
    fig.add_trace(go.Scatter(x=[0,root,root-tip,0,0],y=[0,0,span/2,span/2,0],fill="toself",name="Right half-wing",line=dict(color="#63d4ff",width=3),fillcolor="rgba(50,160,220,.22)"))
    fig.add_trace(go.Scatter(x=[0,root,root-tip,0,0],y=[0,0,-span/2,-span/2,0],fill="toself",name="Left half-wing",line=dict(color="#63d4ff",width=3),fillcolor="rgba(50,160,220,.22)"))
    fig.add_trace(go.Scatter(x=[root/2,root/2],y=[-span/2,span/2],mode="lines",name="Root reference",line=dict(color="#f5c45b",dash="dash")))
    fig.update_layout(title="Trapezoidal cropped-delta planform (schematic)",xaxis_title="Chordwise coordinate (m)",yaxis_title="Spanwise coordinate (m)",yaxis=dict(scaleanchor="x",scaleratio=1))
    chart(fig,480)
    cols=st.columns(4)
    with cols[0]: kpi("Span",f"{span:.2f}","m")
    with cols[1]: kpi("Root chord",f"{root:.2f}","m")
    with cols[2]: kpi("Tip chord",f"{tip:.2f}","m")
    with cols[3]: kpi("Wing area",f"{p.wing_area_m2:.3f}","m²")
    st.markdown("### Derived geometry")
    st.dataframe(pd.DataFrame({"Parameter":["Planform area","Aspect ratio","Weight","Density","Oswald efficiency"],"Value":[p.wing_area_m2,p.aspect_ratio,p.weight_n,p.rho_kg_m3,p.oswald_efficiency],"Unit":["m²","—","N","kg/m³","—"]}),hide_index=True,use_container_width=True)

elif page=="Theory & Methodology":
    st.markdown("## Mathematical model")
    st.markdown("### 1 · Lift coefficient")
    st.latex(r"C_L=C_{L_\alpha}\alpha+C_{L_{\delta_e}}\delta_e")
    st.markdown("### 2 · Pitching-moment coefficient and mathematical trim")
    st.latex(r"C_m=C_{m_0}+C_{m_\alpha}\alpha+C_{m_{\delta_e}}\delta_e")
    st.latex(r"\delta_e=-\\frac{C_{m_0}+C_{m_\alpha}\alpha}{C_{m_{\delta_e}}}")
    st.markdown("### 3 · Drag polar")
    st.latex(r"C_D=C_{D_0}+\\frac{C_L^2}{\\pi AR e}")
    st.markdown("### 4 · Steady-level-flight lift equilibrium")
    st.latex(r"L=W=qSC_L,\\quad q=\\frac{1}{2}\\rho V^2")
    st.latex(r"V=\\sqrt{\\frac{2W}{\\rho S C_L}}")
    st.markdown("### 5 · Thrust and power required (simplified)")
    st.latex(r"T_{req}\\approx D=qSC_D")
    st.latex(r"P_{req}=D\\,V")
    st.markdown("### Workflow")
    st.code("Input parameters\\n      ↓\\nGeometry: S, AR\\n      ↓\\nLinear CL & Cm model\\n      ↓\\nElevator trim relation\\n      ↓\\nDrag polar\\n      ↓\\nLevel-flight speed from lift equilibrium\\n      ↓\\nDrag ≈ thrust required; power = drag × speed\\n      ↓\\nPlots, tables & CSV export",language="text")
    st.warning("Equations are applied within the model's assumed linear operating regime. The trim equation solves a moment-coefficient relation only; it does not independently prove that lift, thrust, stability and control constraints are simultaneously achievable.")

elif page=="Trim & Controls":
    st.markdown("## Trim & control analysis")
    fig=go.Figure()
    fig.add_trace(go.Scatter(x=df.alpha_deg,y=df.elevator_trim_deg,mode="lines+markers",name="Mathematical elevator trim"))
    fig.add_hline(y=p.elevator_limit_deg,line_dash="dash",annotation_text="Illustrative limit")
    fig.add_hline(y=-p.elevator_limit_deg,line_dash="dash")
    fig.update_layout(title="Predicted elevator deflection vs angle of attack",xaxis_title="Angle of attack (deg)",yaxis_title="Elevator deflection (deg)")
    chart(fig)
    fig2=go.Figure()
    fig2.add_trace(go.Scatter(x=df.alpha_deg,y=df.cm_residual,mode="lines+markers",name="Moment coefficient residual"))
    fig2.update_layout(title="Pitching-moment coefficient from trim relation",xaxis_title="Angle of attack (deg)",yaxis_title="Cm")
    chart(fig2)
    st.markdown("### Trim table")
    st.dataframe(df[["alpha_deg","elevator_trim_deg","cm_residual","within_elevator_limit","cl"]],use_container_width=True)
    st.caption("Elevator-limit indicator is based on a configurable illustrative limit; it is not a certified actuator/control limit.")

elif page=="Performance Analysis":
    st.markdown("## Steady-level performance")
    tab1,tab2,tab3,tab4=st.tabs(["Lift & drag","Speed & forces","Thrust","Power"])
    with tab1:
        fig=go.Figure()
        fig.add_trace(go.Scatter(x=df.alpha_deg,y=df.cl,name="CL",mode="lines+markers"))
        fig.add_trace(go.Scatter(x=df.alpha_deg,y=df.cd,name="CD",mode="lines+markers"))
        fig.update_layout(title="Aerodynamic coefficients across AoA",xaxis_title="AoA (deg)",yaxis_title="Coefficient")
        chart(fig)
        fig=go.Figure()
        fig.add_trace(go.Scatter(x=df.alpha_deg,y=df.cl_cd,name="CL/CD",mode="lines+markers"))
        fig.add_trace(go.Scatter(x=df.alpha_deg,y=df.cl32_cd,name="CL^1.5/CD",mode="lines+markers"))
        fig.update_layout(title="Aerodynamic efficiency metrics",xaxis_title="AoA (deg)",yaxis_title="Metric")
        chart(fig)
    with tab2:
        fig=go.Figure()
        for key,label in [("speed_m_s","Speed"),("lift_n","Lift"),("drag_n","Drag")]:
            fig.add_trace(go.Scatter(x=df.alpha_deg,y=df[key],name=label,mode="lines+markers"))
        fig.update_layout(title="Speed and force estimates",xaxis_title="AoA (deg)",yaxis_title="Value (SI)")
        chart(fig)
    with tab3:
        fig=go.Figure()
        fig.add_trace(go.Scatter(x=df.alpha_deg,y=df.thrust_required_n,mode="lines+markers",name="Thrust required"))
        fig.update_layout(title="Thrust required vs AoA",xaxis_title="AoA (deg)",yaxis_title="Thrust (N)")
        chart(fig)
    with tab4:
        fig=go.Figure()
        fig.add_trace(go.Scatter(x=df.alpha_deg,y=df.power_required_w,mode="lines+markers",name="Power required"))
        if len(valid): fig.add_trace(go.Scatter(x=[best.alpha_deg],y=[best.power_required_w],mode="markers",name="Minimum in sweep",marker=dict(size=12)))
        fig.update_layout(title="Power required vs AoA",xaxis_title="AoA (deg)",yaxis_title="Power (W)")
        chart(fig)

elif page=="Design Exploration":
    st.markdown("## Parametric design exploration")
    st.markdown("Explore the impact of **mass** and **air density** on modelled power required, using the selected baseline geometry and aerodynamic parameters.")
    mass_values=np.linspace(max(1,mass*.65),mass*1.4,9)
    density_values=np.linspace(max(.7,rho*.75),rho*1.15,9)
    rows=[]
    for m in mass_values:
        for den in density_values:
            pp=AircraftParameters(mass_kg=float(m),rho_kg_m3=float(den),span_m=span,root_chord_m=root,tip_chord_m=tip,cd0=cd0,oswald_efficiency=e,alpha_max_deg=alpha_max)
            dd=performance_sweep(pp); vv=dd[dd.level_flight_feasible]
            if len(vv):
                b=vv.loc[vv.power_required_w.idxmin()]
                rows.append({"Mass (kg)":m,"Density (kg/m³)":den,"Min sweep power (W)":b.power_required_w,"AoA at min (deg)":b.alpha_deg})
    explore=pd.DataFrame(rows)
    if len(explore):
        fig=px.density_heatmap(explore,x="Density (kg/m³)",y="Mass (kg)",z="Min sweep power (W)",histfunc="avg",title="Minimum modelled power over AoA sweep")
        chart(fig)
        st.dataframe(explore,use_container_width=True)
    st.info("This parametric exploration re-runs the simplified model for each combination. It is a comparative study, not a propulsion-system sizing or aircraft optimization result.")

elif page=="Data & Assumptions":
    st.markdown("## Data, assumptions & limitations")
    st.markdown("### Assumptions")
    st.markdown("- Linear lift and pitching-moment coefficient relationships.\n- Parabolic induced-drag polar with fixed Oswald efficiency.\n- Steady, level flight; lift equals aircraft weight.\n- Thrust required is approximated by drag in the steady condition.\n- Power required is aerodynamic drag multiplied by flight speed.\n- Geometry is represented by a trapezoidal planform approximation.\n- Model outputs are estimates, not experimental or flight-validated data.")
    st.markdown("### Limitations")
    st.markdown("- No nonlinear stall or post-stall aerodynamics.\n- No detailed propeller/motor efficiency or thrust curve.\n- No longitudinal dynamics, stability simulation or flight-control system.\n- No ground effect, gusts, turbulence or altitude variation.\n- The mathematical trim relation does not establish full trim feasibility.\n- Inputs and coefficient values should be checked against the assignment/source data before formal publication.")
    st.markdown("### Export")
    st.download_button("⬇ Download full sweep CSV",df.to_csv(index=False).encode("utf-8"),"cropped_delta_performance.csv","text/csv")
    st.download_button("⬇ Download parameter summary",pd.DataFrame({"parameter":["mass_kg","rho_kg_m3","span_m","root_chord_m","tip_chord_m","cd0","oswald_efficiency","wing_area_m2","aspect_ratio"],"value":[mass,rho,span,root,tip,cd0,e,p.wing_area_m2,p.aspect_ratio]}).to_csv(index=False).encode(),"aircraft_parameters.csv","text/csv")
    st.dataframe(df,use_container_width=True)
