
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Dict

from .factors import FUELS, CYCLES, HOURS_PER_YEAR, MWH_TO_GJ


@dataclass
class EmissionsResult:
    annual_mwh: float
    fuel_energy_gj: float
    annual_co2e_kg: float
    annual_co2e_tonnes: float
    annual_nox_kg: float
    annual_nox_tonnes: float
    carbon_cost: float
    used_efficiency: float
    used_ef_co2e_kg_per_gj: float
    used_nox_g_per_kwh: float


def _clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def estimate(
    *,
    capacity_mw: float,
    capacity_factor: float,
    cycle: str,
    fuel: str,
    carbon_price_per_tonne: float = 0.0,
    efficiency_override: Optional[float] = None,
    ef_co2e_kg_per_gj_override: Optional[float] = None,
    nox_g_per_kwh_override: Optional[float] = None,
    upstream_kgco2e_per_gj: float = 0.0,
    treat_biogenic_as_neutral: bool = True,
) -> Dict[str, float]:
    """
    Estimate annual CO2e and NOx for a turbine.

    Parameters
    ----------
    capacity_mw : Nameplate electrical capacity (MW)
    capacity_factor : 0..1
    cycle : "simple" | "combined"
    fuel : key in factors.FUELS
    carbon_price_per_tonne : carbon price in currency per tCO2e
    efficiency_override : optional 0..1 efficiency to override defaults
    ef_co2e_kg_per_gj_override : override direct CO2e factor
    nox_g_per_kwh_override : override NOx factor (g/kWh electric)
    upstream_kgco2e_per_gj : add upstream CO2e for fuel pathway
    treat_biogenic_as_neutral : if True and fuel.biogenic, sets direct ef to 0
    """
    if fuel not in FUELS:
        raise KeyError(f"Unknown fuel '{fuel}'. Known: {list(FUELS)}")
    if cycle not in CYCLES:
        raise KeyError(f"Unknown cycle '{cycle}'. Known: {list(CYCLES)}")

    cf = _clamp01(capacity_factor)

    eff = (
        efficiency_override
        if efficiency_override is not None
        else CYCLES[cycle]["efficiency"]
    )
    if eff <= 0 or eff > 1:
        raise ValueError("Efficiency must be within (0, 1].")

    fuel_def = FUELS[fuel]

    ef_co2e = (
        0.0
        if (treat_biogenic_as_neutral and fuel_def.get("biogenic", False))
        else fuel_def["ef_co2e_kg_per_gj"]
    )
    if ef_co2e_kg_per_gj_override is not None:
        ef_co2e = ef_co2e_kg_per_gj_override

    nox = fuel_def["nox_g_per_kwh"].get(cycle, 0.0)
    if nox_g_per_kwh_override is not None:
        nox = nox_g_per_kwh_override

    annual_mwh = capacity_mw * HOURS_PER_YEAR * cf
    fuel_energy_gj = (annual_mwh * MWH_TO_GJ) / eff

    # CO2e: direct combustion + upstream pathway
    annual_co2e_kg = fuel_energy_gj * (ef_co2e + upstream_kgco2e_per_gj)

    # NOx based on electric output factor
    annual_nox_kg = annual_mwh * 1000.0 * nox / 1000.0  # (MWh * kWh/MWh * g/kWh) -> g -> kg

    co2e_t = annual_co2e_kg / 1000.0
    nox_t = annual_nox_kg / 1000.0
    carbon_cost = co2e_t * carbon_price_per_tonne

    return EmissionsResult(
        annual_mwh=annual_mwh,
        fuel_energy_gj=fuel_energy_gj,
        annual_co2e_kg=annual_co2e_kg,
        annual_co2e_tonnes=co2e_t,
        annual_nox_kg=annual_nox_kg,
        annual_nox_tonnes=nox_t,
        carbon_cost=carbon_cost,
        used_efficiency=eff,
        used_ef_co2e_kg_per_gj=ef_co2e,
        used_nox_g_per_kwh=nox,
    ).__dict__
