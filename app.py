
from __future__ import annotations
import streamlit as st
from open_turbine_emissions import estimate
from open_turbine_emissions.factors import FUELS, CYCLES

st.set_page_config(page_title="Open Turbine Emissions", layout="wide")
st.title("Open Turbine Emissions")
st.caption("Tiny demo to estimate CO₂e & NOx for gas turbines under fuels, cycles & capacity factors.")

with st.sidebar:
    st.header("Inputs")
    fuel = st.selectbox("Fuel", list(FUELS.keys()), format_func=lambda k: FUELS[k]["name"])    
    cycle = st.radio("Cycle", list(CYCLES.keys()), format_func=lambda k: CYCLES[k]["name"], horizontal=True)

    capacity_mw = st.number_input("Capacity (MW)", min_value=0.1, value=100.0, step=1.0)
    capacity_factor = st.slider("Capacity factor", 0.0, 1.0, 0.7, step=0.01)

    default_eff = CYCLES[cycle]["efficiency"]
    efficiency_override_on = st.checkbox("Override efficiency?", value=False)
    efficiency_override = st.slider("Efficiency (electric)", 0.05, 0.80, default_eff, step=0.01) if efficiency_override_on else None

    ef_override_on = st.checkbox("Override CO₂e factor (kg/GJ)?", value=False)
    ef_override = st.number_input("CO₂e factor override (kg/GJ)", min_value=0.0, value=56.1, step=0.1) if ef_override_on else None

    nox_override_on = st.checkbox("Override NOx factor (g/kWh)?", value=False)
    nox_override = st.number_input("NOx factor override (g/kWh)", min_value=0.0, value=FUELS[fuel]["nox_g_per_kwh"][cycle], step=0.1) if nox_override_on else None

    upstream = st.number_input("Upstream CO₂e for fuel pathway (kg/GJ)", min_value=0.0, value=0.0, step=0.1, help="Add production/transport pathway effects if desired.")

    treat_biogenic_as_neutral = st.checkbox("Treat biogenic CO₂ as neutral (for biomethane)", value=True)

    carbon_price = st.slider("Carbon price (per tCO₂e)", min_value=0.0, max_value=400.0, value=50.0, step=5.0)

res = estimate(
    capacity_mw=capacity_mw,
    capacity_factor=capacity_factor,
    cycle=cycle,
    fuel=fuel,
    carbon_price_per_tonne=carbon_price,
    efficiency_override=efficiency_override,
    ef_co2e_kg_per_gj_override=ef_override,
    nox_g_per_kwh_override=nox_override,
    upstream_kgco2e_per_gj=upstream,
    treat_biogenic_as_neutral=treat_biogenic_as_neutral,
)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Annual generation (MWh)", f"{res['annual_mwh']:,.0f}")
    st.metric("Fuel energy (GJ)", f"{res['fuel_energy_gj']:,.0f}")
with col2:
    st.metric("CO₂e (t/yr)", f"{res['annual_co2e_tonnes']:,.0f}")
    st.metric("NOx (t/yr)", f"{res['annual_nox_tonnes']:,.2f}")
with col3:
    st.metric("Carbon price", f"{carbon_price:,.0f}")
    st.metric("Annual carbon cost", f"{res['carbon_cost']:,.0f}")

st.divider()
st.subheader("Assumptions used")
st.write(
    {
        "cycle": cycle,
        "efficiency": res["used_efficiency"],
        "fuel": fuel,
        "ef_co2e_kg_per_gj": res["used_ef_co2e_kg_per_gj"],
        "nox_g_per_kwh": res["used_nox_g_per_kwh"],
    }
)

st.caption(
    """
    NOTES: Default factors are high-level placeholders; replace with permit or site-specific data. 
    CO₂e includes direct combustion + any supplied upstream factor. Biogenic toggle sets 
    direct CO₂e to 0 for biomethane. NOx is modeled per kWh electric; add abatement if applicable.
    """
)
