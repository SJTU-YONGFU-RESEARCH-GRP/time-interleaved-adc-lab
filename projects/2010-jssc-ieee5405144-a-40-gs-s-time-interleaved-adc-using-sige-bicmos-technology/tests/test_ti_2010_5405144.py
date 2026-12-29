from pathlib import Path
def test_artifacts():
    p = Path(__file__).resolve().parents[1]
    assert (p / "spice" / "ti_2010_5405144_top.spice").stat().st_size > 0
    assert (p / "rtl" / "ti_2010_5405144_digital.v").stat().st_size > 0
