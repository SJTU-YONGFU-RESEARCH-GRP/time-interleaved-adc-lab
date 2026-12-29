from pathlib import Path
def test_artifacts():
    p = Path(__file__).resolve().parents[1]
    assert (p / "spice" / "ti_2024_10531072_top.spice").stat().st_size > 0
    assert (p / "rtl" / "ti_2024_10531072_digital.v").stat().st_size > 0
