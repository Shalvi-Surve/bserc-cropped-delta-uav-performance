# ✈️ Cropped Delta Wing UAV — Trim, Thrust & Power Analysis

<p align="center">
  <strong>Computational Aerodynamic Performance Analysis of a Cropped Delta Wing UAV</strong><br>
  An analytical aircraft performance model with an interactive Streamlit engineering dashboard.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-Aerospace%20Engineering-0A192F?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?style=for-the-badge&logo=numpy" />
  <img src="https://img.shields.io/badge/Plotly-Interactive%20Plots-3F4F75?style=for-the-badge&logo=plotly" />
</p>

---

## 📌 Project Overview

This project investigates the aerodynamic performance characteristics of a conceptual **cropped delta wing UAV** through a computational analytical framework.

The model explores the relationship between angle of attack, aerodynamic coefficients, elevator trim, flight velocity, thrust requirement, and aerodynamic power under a simplified steady-level-flight framework.

A modular Python computational model is integrated with an interactive Streamlit dashboard to facilitate aircraft configuration exploration, aerodynamic visualization, performance analysis, and parametric investigation.

The project focuses on establishing an analytical baseline for understanding the aerodynamic and performance relationships governing a cropped delta wing aircraft configuration.

---

## 🎯 Objectives

- Develop a computational model for a cropped delta wing UAV configuration.
- Estimate lift and pitching-moment characteristics over an angle-of-attack sweep.
- Investigate the mathematical elevator-trim condition.
- Estimate flight velocity under simplified steady-level-flight assumptions.
- Evaluate drag, thrust requirement and aerodynamic power.
- Explore performance trends through parametric and sensitivity analysis.
- Develop an interactive dashboard for visualizing and exploring model outputs.

---

## 🛩️ Aircraft Configuration

The aircraft is represented using a simplified trapezoidal cropped-delta wing planform.

| Parameter | Value |
|---|---:|
| Wing Root Chord | 0.90 m |
| Wing Tip Chord | 0.15 m |
| Wingspan | 1.50 m |
| Wing Area | 0.7875 m² |
| Aspect Ratio | 2.857 |
| Oswald Efficiency Factor | 0.89 |
| Zero-Lift Drag Coefficient | 0.03 |
| Aircraft Mass | 3.5 kg |
| Gravitational Acceleration | 10 m/s² |
| Air Density | 1.225 kg/m³ |

<sub>Model parameters are treated as the project's analytical baseline. Aerodynamic coefficient conventions and assumptions should be verified against their original sources before interpreting the outputs.</sub>

---

## ⚙️ Computational Methodology

The analytical framework evaluates aircraft performance through a sequential computational workflow.

```mermaid
flowchart TD
    A[Aircraft Configuration & Parameters] --> B[Wing Geometry Analysis]
    B --> C[Angle of Attack Sweep]
    C --> D[Aerodynamic Coefficient Estimation]
    D --> E[Elevator Trim Analysis]
    D --> F[Drag Estimation]
    F --> G[Steady-Level Flight Speed]
    G --> H[Thrust Requirement]
    H --> I[Aerodynamic Power]
    E --> J[Performance Visualization]
    I --> J
```

### 1. Wing Geometry

The wing is represented using a trapezoidal planform.

Wing area:

\[
S = \frac{b(c_r+c_t)}{2}
\]

Aspect ratio:

\[
AR = \frac{b^2}{S}
\]

Where:

- \(b\) — wingspan
- \(c_r\) — root chord
- \(c_t\) — tip chord
- \(S\) — wing planform area

### 2. Lift Coefficient Model

The lift coefficient is estimated using a linear aerodynamic relationship:

\[
C_L = C_{L_0} + C_{L_\alpha}\alpha
\]

The model evaluates the variation of lift coefficient with angle of attack over the selected analysis range.

### 3. Pitching Moment and Elevator Trim

The pitching-moment model is used to investigate the mathematical trim condition.

\[
C_m = C_{m_0}+C_{m_\alpha}\alpha+C_{m_{\delta_e}}\delta_e
\]

The trim condition is obtained by setting:

\[
C_m = 0
\]

The resulting elevator deflection is estimated algebraically for the evaluated angle-of-attack conditions.

### 4. Drag Model

Drag is estimated using a simplified parabolic drag polar:

\[
C_D = C_{D_0}+\frac{C_L^2}{\pi AR e}
\]

Where:

- \(C_{D_0}\) — zero-lift drag coefficient
- \(AR\) — aspect ratio
- \(e\) — Oswald efficiency factor

### 5. Steady-Level-Flight Velocity

Under the simplified steady-level-flight lift-equilibrium assumption:

\[
L = W
\]

\[
\frac{1}{2}\rho V^2 S C_L = W
\]

The corresponding velocity estimate is:

\[
V = \sqrt{\frac{2W}{\rho S C_L}}
\]

This calculation is applicable only where the model's lift coefficient and assumptions yield a physically meaningful solution.

### 6. Thrust and Aerodynamic Power

Drag force:

\[
D = \frac{1}{2}\rho V^2 S C_D
\]

The thrust requirement is approximated under the steady-flight assumption:

\[
T_{\text{required}}\approx D
\]

Aerodynamic power:

\[
P_{\text{aero}} = D V
\]

These estimates represent aerodynamic power associated with the modelled drag and velocity, rather than validated engine or propulsive-system power requirements.

---

## 📊 Analysis & Features

### Aerodynamic Analysis
- Angle-of-attack sweep.
- Lift coefficient estimation.
- Drag coefficient estimation.
- Lift-to-drag ratio evaluation.
- Drag polar visualization.

### Trim Analysis
- Pitching-moment evaluation.
- Mathematical elevator-trim calculation.
- Elevator deflection trends across the analyzed conditions.

### Flight Performance
- Simplified steady-level-flight velocity estimates.
- Drag and thrust requirement analysis.
- Aerodynamic power estimation.
- Performance trends across operating conditions.

### Parametric Exploration
- Interactive aircraft configuration parameters.
- Performance sensitivity investigation.
- Comparative visualization of model outputs.

### Interactive Dashboard
The Streamlit dashboard provides an interactive interface for exploring the computational model.

Dashboard modules include:

- **Project Overview** — project context, model summary and key performance indicators.
- **Aircraft Geometry** — wing configuration and geometric parameter exploration.
- **Aerodynamics** — aerodynamic coefficient analysis.
- **Trim & Stability** — mathematical trim and pitching-moment investigation.
- **Thrust & Power** — thrust and aerodynamic power estimation.
- **Flight Envelope** — performance exploration across selected conditions.
- **Results Explorer** — numerical results, data tables and downloadable outputs.
- **Methodology** — mathematical model and computational assumptions.

---

## 📈 Results

The analytical baseline evaluates the aircraft over a sampled angle-of-attack sweep from **0° to 12°**, using increments of **0.5°**.

| Metric | Baseline Result |
|---|---:|
| Wing Area | 0.7875 m² |
| Aspect Ratio | 2.857 |
| Aircraft Weight | 35 N |
| Angle-of-Attack Samples | 25 |
| Sampled Angle-of-Attack Range | 0°–12° |
| Lowest Sampled Aerodynamic Power | 48.74 W |
| Angle of Attack at Lowest Sampled Power | 12° |
| Velocity at Sampled Power Point | 11.21 m/s |
| Thrust at Sampled Power Point | 4.35 N |

The sampled minimum-power point occurs at the upper boundary of the evaluated angle-of-attack range. It is therefore a minimum within the sampled domain and should not be interpreted as a global or unconstrained optimum.

<sub>Results represent computational outputs from the project's simplified analytical model and are not experimentally validated aircraft performance data.</sub>

---

## 🖥️ Dashboard Preview

The dashboard is designed around a dark aerospace-inspired interface with interactive visualizations, engineering parameters, performance metrics and analytical plots.

<!-- Add dashboard screenshots here -->

<!-- Example:
![Dashboard Overview](media/dashboard_overview.png)
![Aerodynamic Analysis](media/aerodynamic_analysis.png)
-->

---

## 🧰 Technology Stack

| Technology | Application |
|---|---|
| Python | Computational modelling and application development |
| NumPy | Numerical computations |
| Pandas | Data processing and tabular analysis |
| Plotly | Interactive data visualization |
| Streamlit | Interactive engineering dashboard |
| Matplotlib | Plot generation where applicable |
| pytest | Software testing |

---

## 📁 Repository Structure

```text
bserc-cropped-delta-uav-performance/
│
├── app.py
├── PROJECT_PROPOSAL.md
├── README.md
├── requirements.txt
│
├── docs/
│   ├── project_presentation/
│   │   └── Cropped_Delta_UAV_Presentation.pptx
│   │
│   ├── technical_report/
│   │   └── Cropped_Delta_UAV_Trim_Thrust_Power_Report.docx
│   │
│   └── references/
│
├── media/
│   └── project_diagrams/
│
├── notebooks/
│   └── exploratory_analysis.ipynb
│
├── results/
│   ├── generated_data/
│   │   └── performance_sweep.csv
│   │
│   ├── plots/
│   │   ├── cd.png
│   │   ├── cl.png
│   │   ├── cl32_cd.png
│   │   ├── cl_cd.png
│   │   ├── elevator_trim_deg.png
│   │   ├── power_required_w.png
│   │   ├── speed_m_s.png
│   │   └── thrust_required_n.png
│   │
│   └── tables/
│       └── performance_table.csv
│
├── src/
│   ├── aerodynamic_model.py
│   ├── main.py
│   ├── parameters.py
│   ├── power_analysis.py
│   ├── thrust_analysis.py
│   ├── trim_analysis.py
│   └── visualization.py
│
└── tests/
    └── test_model.py
```

---

## 🚀 Installation & Execution

### Prerequisites

- Python 3.10+ recommended
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/Shalvi-Surve/bserc-cropped-delta-uav-performance.git
cd bserc-cropped-delta-uav-performance
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Analytical Model

```bash
python src/main.py
```

### 5. Launch the Interactive Dashboard

```bash
streamlit run app.py
```

### 6. Run Tests

```bash
pytest -q
```

---

## 📄 Project Deliverables

| Deliverable | Location |
|---|---|
| Technical Report | [`docs/technical_report/`](docs/technical_report/) |
| Project Presentation | [`docs/project_presentation/`](docs/project_presentation/) |
| Analytical Model | [`src/`](src/) |
| Interactive Dashboard | [`app.py`](app.py) |
| Exploratory Notebook | [`notebooks/`](notebooks/) |
| Generated Results | [`results/`](results/) |
| Test Suite | [`tests/`](tests/) |

---

## ⚠️ Model Limitations

This project implements a simplified analytical aerodynamic model and should be interpreted within its assumptions.

- **Linear aerodynamic relationships:** lift and pitching-moment coefficients are approximated using linear relationships.
- **Simplified drag polar:** induced drag is modelled using a conventional parabolic approximation.
- **Limited angle-of-attack domain:** the evaluated sweep does not establish validated stall or post-stall characteristics.
- **Delta-wing aerodynamic complexity:** vortex-dominated and nonlinear aerodynamic phenomena are not explicitly modelled.
- **Trim interpretation:** mathematical trim does not establish dynamic stability, controllability or physical flight trim.
- **Propulsion simplification:** thrust is approximated from aerodynamic drag under steady-flight assumptions.
- **No CFD validation:** the model has not been validated against computational fluid dynamics results.
- **No experimental validation:** no wind-tunnel or flight-test validation is claimed.
- **Coefficient verification:** source values, units, reference conventions and sign conventions must be confirmed before engineering interpretation.

The project is intended for **educational, analytical and computational exploration**, not flight-critical aircraft design or operational UAV deployment.

---

## 🔭 Future Work

Potential extensions include:

- Nonlinear aerodynamic modelling.
- Reynolds-number-dependent aerodynamic analysis.
- Improved cropped-delta-wing aerodynamic characterization.
- CFD-based validation and comparison.
- Wind-tunnel validation.
- Propeller and propulsion-system integration.
- Motor, propeller and thrust matching.
- Dynamic flight simulation.
- Flight-envelope and stability analysis.
- Optimization under realistic constraints.

---

## 📚 Documentation

- **Technical Report:** [`docs/technical_report/`](docs/technical_report/)
- **Presentation:** [`docs/project_presentation/`](docs/project_presentation/)
- **Project Proposal:** [`PROJECT_PROPOSAL.md`](PROJECT_PROPOSAL.md)

---

## 👩‍💻 Author

**Shalvi Atul Surve**

Computer Science & Engineering | AI/ML | Computational Engineering

GitHub: [@Shalvi-Surve](https://github.com/Shalvi-Surve)

---

<p align="center">
  <i>Computational exploration of aerodynamic performance, trim, thrust and power requirements for a cropped delta wing UAV.</i>
</p>
