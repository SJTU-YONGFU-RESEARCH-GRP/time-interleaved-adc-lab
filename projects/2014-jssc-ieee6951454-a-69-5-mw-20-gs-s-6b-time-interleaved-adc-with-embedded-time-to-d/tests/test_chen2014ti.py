"""Pytest verification suite for Chen & Pileggi (JSSC Dec. 2014, ieee6951454)."""
import csv
from pathlib import Path
import numpy as np
import sys

PROJ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJ / "src"))
import chen2014ti_adc as mod


def test_6_of_12_offset_and_20gsps_tdc_cal():
    rng = np.random.default_rng(123)
    raw_os = rng.normal(0.0, 15.0, 12)
    sel = mod.select_6_of_12_min_offset(raw_os)
    assert sel["cal_mean_mv"] < 0.5
    m_u = mod.simulate_20gsps_ti8_tdc_cal(8.18, cal_en=False)
    m_c = mod.simulate_20gsps_ti8_tdc_cal(8.18, cal_en=True)
    assert m_c["sndr_db"] > 30.5 and m_c["sfdr_db"] > 39.0
    assert m_c["sndr_db"] > m_u["sndr_db"] + 10.0


def test_sky130_tdc_delay_cal_comp_erbw_and_noise():
    lin = list(csv.DictReader((PROJ / "data" / "sky130_dc_linearity.csv").open()))
    assert len(lin) == 16
    inl_b = max(abs(float(r["inl_before_lsb"])) for r in lin)
    inl_a = max(abs(float(r["inl_after_lsb"])) for r in lin)
    assert inl_b > 0.25 and inl_a < 0.65 and inl_a < 0.25 * inl_b
    cpvt = list(csv.DictReader((PROJ / "data" / "sky130_comp_wc_pvt.csv").open()))
    assert len(cpvt) == 4 and all(int(r["resolved_count"]) >= 10 for r in cpvt)
    cmc = list(csv.DictReader((PROJ / "data" / "sky130_comp_wc_mc.csv").open()))
    assert len(cmc) == 100
    erbw = list(csv.DictReader((PROJ / "data" / "erbw_sweep.csv").open()))
    assert len(erbw) >= 6
    tn = list(csv.DictReader((PROJ / "data" / "sky130_tran_noise_metrics.csv").open()))
    assert float(tn[1]["delta_floor_db"]) > 20.0
