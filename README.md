# Launch-Vehicle Trajectory, Staging and Liquid-Rocket Preliminary Design

A Python implementation inspired by **AE734 – Design of Modern Rockets, Assignment 1** at IIST.

The assignment contains three major tasks:

1. determine the trajectory of a sounding rocket;
2. estimate stage-wise propellant and empty masses for a multistage launch vehicle;
3. perform first-level liquid-rocket engine sizing and compare the result with NASA CEA / RPA.

The uploaded assignment sheet provides the task definitions but does **not** provide all numerical inputs required for a unique solution. In particular, it does not include:

- RH-300 thrust/mass/aerodynamic data;
- the stage-wise \(I_{sp}\) values and structural mass ratios to use for LVM3;
- the student's independently selected launch-vehicle design;
- the student's selected propellant pair, mixture ratio or thrust level;
- NASA CEA / RPA output files.

This repository therefore separates:

- **assignment-derived equations/workflow**, and
- **clearly labelled example configuration values** used only to demonstrate the code.

No example number is presented as the student's original submitted result.

---

# Part 1 — Sounding-Rocket Trajectory

A vertical point-mass trajectory model is implemented:

\[
\dot h = v
\]

\[
\dot v
=
\frac{T-D}{m}
-g(h)
\]

\[
\dot m=-\dot m_p.
\]

Aerodynamic drag is

\[
D=
\frac{1}{2}\rho(h)v|v|C_DA.
\]

Gravity varies with altitude as

\[
g(h)
=
g_0
\left(
\frac{R_E}{R_E+h}
\right)^2.
\]

The model supports:

- powered ascent;
- burnout;
- coast to apogee;
- configurable thrust;
- configurable propellant mass;
- configurable burn time;
- configurable \(C_D\) and reference area.

The assignment asks for both an RH-300-based case and a student-selected sounding rocket. Since RH-300 parameters are not contained in the uploaded sheet, the repository includes a `config/example_vehicle.json` file that is explicitly marked as an **illustrative placeholder** to be replaced with the actual values used in the coursework.

---

# Part 2 — Multistage Mass Sizing

For a stage with effective exhaust velocity

\[
c_i=I_{sp,i}g_0,
\]

the ideal rocket equation gives

\[
\Delta V_i
=
I_{sp,i}g_0
\ln
\left(
\frac{m_{0,i}}{m_{f,i}}
\right).
\]

The structural coefficient is defined as

\[
\epsilon_i
=
\frac{m_{E,i}}
{m_{E,i}+m_{p,i}}.
\]

For a required stage \(\Delta V_i\), known payload-above-stage mass \(m_L\), \(I_{sp,i}\), and \(\epsilon_i\), the code solves for:

- stage wet mass;
- propellant mass \(m_p\);
- empty mass \(m_E\);
- stage initial mass;
- stage final mass.

The repository works from the **upper stage downward**, because each lower stage must carry the complete mass of all stages and payload above it.

## LVM3 task

The assignment specifies:

- payload mass = 3500 kg;
- total target \(\Delta V\) written in the sheet as `12400s`.

The document does not provide the required stage \(I_{sp}\), structural ratios, or an unambiguous unit for `12400s`. Therefore the repository does **not** silently invent an LVM3 solution. Instead, it contains a configurable stage table where the exact values used in the original coursework can be entered.

---

# Part 3 — Preliminary Liquid-Rocket Engine Design

The engine-design module accepts:

- thrust \(F\);
- chamber pressure \(p_c\);
- exit pressure \(p_e\);
- ambient pressure \(p_a\);
- ratio of specific heats \(\gamma\);
- characteristic velocity \(c^*\);
- chamber temperature \(T_c\);
- propellant molecular weight;
- mixture ratio;
- estimated thrust coefficient \(C_F\).

The thrust coefficient relation is

\[
F=C_Fp_cA_t.
\]

Thus,

\[
A_t=
\frac{F}{C_Fp_c}.
\]

The throat diameter is

\[
d_t=2\sqrt{\frac{A_t}{\pi}}.
\]

The mass-flow rate is estimated using

\[
\dot m=
\frac{p_cA_t}{c^*}.
\]

The area ratio is determined from the isentropic Mach-area relation

\[
\frac{A}{A^*}
=
\frac{1}{M}
\left[
\frac{2}{\gamma+1}
\left(
1+\frac{\gamma-1}{2}M^2
\right)
\right]^{
\frac{\gamma+1}{2(\gamma-1)}
}.
\]

The exit Mach number is found from

\[
\frac{p_e}{p_c}
=
\left(
1+\frac{\gamma-1}{2}M_e^2
\right)^{
-\gamma/(\gamma-1)
}.
\]

The module then calculates:

- throat area and diameter;
- exit Mach number;
- expansion ratio;
- exit area and diameter;
- mass-flow estimate;
- effective exhaust velocity;
- idealized \(I_{sp}\);
- oxidizer/fuel mass flow from mixture ratio;
- simple converging-chamber dimensions;
- approximate bell-nozzle contour coordinates.

---

# NASA CEA / RPA Comparison

The original assignment explicitly asks for comparison with NASA CEA or RPA.

This repository does **not** fabricate those software outputs.

A comparison CSV template is generated:

```text
outputs/cea_rpa_comparison_template.csv
```

with fields for:

- chamber temperature;
- \(c^*\);
- \(C_F\);
- \(I_{sp}\);
- exit Mach number;
- exit temperature;
- molecular weight;
- \(\gamma\).

The user's actual CEA/RPA values can be pasted into the template and compared with the preliminary analytical model.

---

# Repository Structure

```text
IIST_Launch_Vehicle_Preliminary_Design/
├── README.md
├── requirements.txt
├── main.py
├── .gitignore
├── config/
│   └── example_vehicle.json
├── src/
│   ├── __init__.py
│   ├── atmosphere.py
│   ├── trajectory.py
│   ├── staging.py
│   └── engine.py
└── outputs/
```

---

# Run

```bash
pip install -r requirements.txt
python main.py
```

---

# Generated Outputs

- sounding-rocket trajectory CSV
- altitude vs time plot
- velocity vs time plot
- mass vs time plot
- multistage mass-sizing CSV
- engine-sizing JSON
- nozzle contour CSV
- nozzle contour plot
- CEA/RPA comparison template

---

# Key Concepts Demonstrated

- sounding-rocket trajectory integration
- gravity variation with altitude
- atmospheric drag
- rocket equation
- multistage mass sizing
- structural mass fraction
- liquid-rocket mass flow
- characteristic velocity
- thrust coefficient
- nozzle throat sizing
- expansion ratio
- isentropic nozzle flow
- bell-nozzle geometry
- NASA CEA / RPA validation workflow

---

# Academic Context

Personal implementation based on **AE734 – Design of Modern Rockets, Assignment 1** at IIST.
