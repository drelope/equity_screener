from scripts import build_exposure_report as exposure


def test_normalize_sector_maps_known_aliases():
    assert exposure.normalize_sector("Financial Services") == "financial_services"
    assert exposure.normalize_sector("Real Estate") == "realestate"
    assert exposure.normalize_sector("Technology") == "technology"


def test_compare_sectors_flags_relative_breach():
    rows = exposure.compare_sectors(
        {"technology": 0.20, "energy": 0.02}, {"technology": 0.10, "energy": 0.04}, 5.0
    )
    by_sector = {row["sector"]: row for row in rows}
    assert by_sector["technology"]["breach"] is True
    assert by_sector["technology"]["relative_diff_pct"] == 100.0
    assert by_sector["energy"]["breach"] is True
    assert by_sector["energy"]["relative_diff_pct"] == -50.0


def test_compare_sectors_zero_benchmark_weight_is_a_breach():
    rows = exposure.compare_sectors({"new_sector": 0.01}, {}, 5.0)
    assert rows[0]["relative_diff_pct"] is None
    assert rows[0]["breach"] is True


def test_compare_sectors_within_tolerance_passes():
    rows = exposure.compare_sectors({"technology": 0.102}, {"technology": 0.10}, 5.0)
    assert rows[0]["breach"] is False
