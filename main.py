from pathlib import Path
import json

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.trajectory import RocketConfig,simulate_vertical_trajectory
from src.staging import size_multistage
from src.engine import design_engine,bell_nozzle_contour

ROOT=Path(".")
OUT=ROOT/"outputs"
OUT.mkdir(exist_ok=True)

with (ROOT/"config"/"example_vehicle.json").open("r",encoding="utf-8") as f:
    CFG=json.load(f)

def run_trajectory():
    c=CFG["sounding_rocket_example"]
    rocket=RocketConfig(**c)
    result=simulate_vertical_trajectory(rocket)

    df=pd.DataFrame({
        "time_s":result["time_s"],
        "altitude_m":result["altitude_m"],
        "velocity_m_s":result["velocity_m_s"],
        "mass_kg":result["mass_kg"]
    })
    df.to_csv(OUT/"sounding_rocket_trajectory.csv",index=False)

    for col,ylabel,filename,title in [
        ("altitude_m","Altitude (m)","sounding_rocket_altitude.png","Sounding-Rocket Altitude"),
        ("velocity_m_s","Velocity (m/s)","sounding_rocket_velocity.png","Sounding-Rocket Velocity"),
        ("mass_kg","Mass (kg)","sounding_rocket_mass.png","Sounding-Rocket Mass")
    ]:
        fig,ax=plt.subplots(figsize=(8,5))
        ax.plot(df.time_s,df[col])
        ax.axvline(c["burn_time_s"],linestyle="--",label="Burnout")
        ax.set_xlabel("Time (s)")
        ax.set_ylabel(ylabel)
        ax.set_title(title)
        ax.grid(alpha=.3)
        ax.legend()
        fig.tight_layout()
        fig.savefig(OUT/filename,dpi=180)
        plt.close(fig)

    summary={
        k:v for k,v in result.items()
        if not isinstance(v,np.ndarray)
    }
    with (OUT/"sounding_rocket_summary.json").open("w",encoding="utf-8") as f:
        json.dump(summary,f,indent=2)

    return summary

def run_staging():
    c=CFG["multistage_example"]
    stages=size_multistage(c["payload_mass_kg"],c["stages"])
    df=pd.DataFrame(stages)
    df.to_csv(OUT/"multistage_mass_sizing.csv",index=False)
    return df

def run_engine():
    c=CFG["engine_example"]
    result=design_engine(c)
    with (OUT/"engine_sizing.json").open("w",encoding="utf-8") as f:
        json.dump(result,f,indent=2)

    x,r=bell_nozzle_contour(
        result["throat_diameter_m"],
        result["exit_diameter_m"],
        c.get("bell_length_fraction",0.8)
    )
    contour=pd.DataFrame({
        "x_m":x,
        "upper_radius_m":r,
        "lower_radius_m":-r
    })
    contour.to_csv(OUT/"bell_nozzle_contour.csv",index=False)

    fig,ax=plt.subplots(figsize=(9,4))
    ax.plot(x,r)
    ax.plot(x,-r)
    ax.set_xlabel("Axial coordinate (m)")
    ax.set_ylabel("Radius (m)")
    ax.set_title("Illustrative Smooth Bell-Nozzle Approximation")
    ax.set_aspect("equal",adjustable="box")
    ax.grid(alpha=.25)
    fig.tight_layout()
    fig.savefig(OUT/"bell_nozzle_contour.png",dpi=180)
    plt.close(fig)

    # Template for real CEA/RPA comparison.
    pd.DataFrame([
        {
            "quantity":"Chamber temperature (K)",
            "analytical_or_input":c["chamber_temperature_k"],
            "NASA_CEA":"",
            "RPA":""
        },
        {
            "quantity":"Characteristic velocity c* (m/s)",
            "analytical_or_input":c["characteristic_velocity_m_s"],
            "NASA_CEA":"",
            "RPA":""
        },
        {
            "quantity":"Thrust coefficient CF",
            "analytical_or_input":c["estimated_thrust_coefficient"],
            "NASA_CEA":"",
            "RPA":""
        },
        {
            "quantity":"Effective Isp (s)",
            "analytical_or_input":result["effective_isp_from_CF_cstar_s"],
            "NASA_CEA":"",
            "RPA":""
        },
        {
            "quantity":"Exit Mach number",
            "analytical_or_input":result["exit_mach"],
            "NASA_CEA":"",
            "RPA":""
        }
    ]).to_csv(OUT/"cea_rpa_comparison_template.csv",index=False)

    return result

def main():
    traj=run_trajectory()
    stages=run_staging()
    engine=run_engine()

    print("Illustrative repository configuration")
    print("-----------------------------------")
    print(f"Sounding-rocket apogee: {traj['apogee_m']/1000:.3f} km")
    print(f"Sounding-rocket flight time: {traj['flight_time_s']:.3f} s")

    print("\nMultistage example:")
    print(stages[[
        "name","delta_v_m_s","stage_wet_mass_kg",
        "empty_mass_kg","propellant_mass_kg",
        "stage_initial_mass_kg"
    ]].to_string(index=False))

    print("\nEngine example:")
    for key in [
        "mass_flow_kg_s","throat_diameter_m",
        "exit_mach","area_ratio_Ae_At",
        "exit_diameter_m","effective_isp_from_CF_cstar_s"
    ]:
        print(f"{key}: {engine[key]}")

    print("\nAll numbers above are generated from the example config,")
    print("not claimed as the original coursework-selected design.")
    print("Outputs:",OUT.resolve())

if __name__=="__main__":
    main()
