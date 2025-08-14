
# open-turbine-emissions

Tiny Python lib + Streamlit demo that estimates turbine **CO₂e** and **NOx** for simple/combined cycle across fuels and capacity factors. Includes a carbon‑price slider in the demo.

> ⚠️ Assumptions: Defaults are generic industry ballparks for educational use only. Always replace with site-specific performance & emissions data when available.

## Install (dev)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
```

## Run the Streamlit demo
```bash
streamlit run app.py
```

## Quick API example
```python
from open_turbine_emissions import estimate

result = estimate(
    capacity_mw=100,
    capacity_factor=0.7,
    cycle="combined",
    fuel="natural_gas",
    carbon_price_per_tonne=50.0,
)
print(result["annual_co2e_tonnes"], result["annual_nox_tonnes"]) 
```

## Model summary
- Annual electricity (MWh): **capacity_mw × 8,760 × capacity_factor**
- Fuel energy (GJ): **MWh × 3.6 / efficiency**
- Direct CO₂e (kg): **fuel_energy_gj × ef_co2e_kg_per_gj + upstream_kg_per_gj × fuel_energy_gj** (biogenic CH₄ can be treated as neutral by setting `biogenic=True` for a fuel)
- NOx (kg): **annual_mwh × 1,000 × nox_g_per_kwh**
- Carbon cost: **(CO₂e tonnes) × carbon_price_per_tonne**

### Defaults (editable in `factors.py`)
- Cycle efficiencies (electric): simple 0.35, combined 0.58
- CO₂ factors (kg/GJ fuel): natural_gas 56.1, diesel 74.1, kerosene 73.3, hydrogen 0.0, ammonia 0.0, biomethane 56.1 (biogenic)
- NOx factors (g/kWh electric): broad, conservative placeholders. Replace with stack test or permit values.

## Testing
```bash
pytest -q
```

## License
MIT (see LICENSE)
