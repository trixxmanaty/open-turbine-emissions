
from __future__ import annotations

# ⚠️ Defaults below are broad placeholders (kg CO2e per GJ fuel), intended for
# educational use. Replace with your site's or jurisdiction's specific factors.
FUELS = {
    "natural_gas": {
        "name": "Natural gas",
        "ef_co2e_kg_per_gj": 56.1,  # direct combustion
        "biogenic": False,
        # NOx factors in g/kWh electric output
        "nox_g_per_kwh": {"simple": 0.5, "combined": 0.3},
    },
    "diesel": {
        "name": "Diesel",
        "ef_co2e_kg_per_gj": 74.1,
        "biogenic": False,
        "nox_g_per_kwh": {"simple": 3.0, "combined": 1.8},
    },
    "kerosene": {
        "name": "Kerosene/Jet-A",
        "ef_co2e_kg_per_gj": 73.3,
        "biogenic": False,
        "nox_g_per_kwh": {"simple": 2.0, "combined": 1.2},
    },
    "hydrogen": {
        "name": "Hydrogen (direct combustion)",
        "ef_co2e_kg_per_gj": 0.0,  # direct CO2 = 0; upstream depends on H2 route
        "biogenic": False,
        "nox_g_per_kwh": {"simple": 1.5, "combined": 0.9},
    },
    "ammonia": {
        "name": "Ammonia (NH3)",
        "ef_co2e_kg_per_gj": 0.0,  # direct CO2 = 0; upstream depends on route
        "biogenic": False,
        "nox_g_per_kwh": {"simple": 4.0, "combined": 2.4},
    },
    "biomethane": {
        "name": "Biomethane/RNG",
        "ef_co2e_kg_per_gj": 56.1,  # combustion same as NG; can be treated as biogenic
        "biogenic": True,
        "nox_g_per_kwh": {"simple": 0.5, "combined": 0.3},
    },
}

CYCLES = {
    "simple": {"name": "Simple cycle", "efficiency": 0.35},
    "combined": {"name": "Combined cycle", "efficiency": 0.58},
}

HOURS_PER_YEAR = 8760
MWH_TO_GJ = 3.6
