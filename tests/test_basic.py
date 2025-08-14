
from open_turbine_emissions import estimate


def test_runs():
    r = estimate(
        capacity_mw=50,
        capacity_factor=0.5,
        cycle="simple",
        fuel="natural_gas",
        carbon_price_per_tonne=100.0,
    )
    assert r["annual_mwh"] > 0
    assert r["annual_co2e_tonnes"] >= 0
