"""Pytest verification suite for Gupta, Inerfield & Wang (JSSC Dec. 2006, ieee4014613)."""
import csv
from pathlib import Path
import numpy as np
import sys

PROJ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJ / "src"))
import gupta2006_ti8_adc as mod


def test_1gsps_ti8_og_cal_and_single_fs_skew_immunity():
    # Paper Fig. 11 (5 MHz): Uncal SNDR ~ 41 dB -> Cal SNDR >= 54.5 dB, SFDR >= 57.5 dB!
    m_u = mod.simulate_1gsps_ti8_adc(5.0, og_cal=False, use_single_fs_switch=True)
    m_c = mod.simulate_1gsps_ti8_adc(5.0, og_cal=True, use_single_fs_switch=True)
    assert m_c["sndr_db"] > 54.5 and m_c["sfdr_db"] > 57.5
    assert m_c["sndr_db"] > m_u["sndr_db"] + 12.0
    # At 400 MHz near Nyquist, single Fs main switch eliminates 10-ps sub-ADC skew collapse!
    m_skew = mod.simulate_1gsps_ti8_adc(400.0, og_cal=True, use_single_fs_switch=False)
    m_noskew = mod.simulate_1gsps_ti8_adc(400.0, og_cal=True, use_single_fs_switch=True)
    assert m_noskew["sndr_db"] > m_skew["sndr_db"] + 10.0


def test_sky130_ti_sh_pvt_comp_erbw_and_noise():
    lin = list(csv.DictReader((PROJ / "data" / "sky130_dc_linearity.csv").open()))
    assert len(lin) == 16
    inl_b = max(abs(float(r["inl_before_lsb"])) for r in lin)
    inl_a = max(abs(float(r["inl_after_lsb"])) for r in lin)
    assert inl_b > 0.15 and inl_a < 0.22 and inl_a < 0.40 * inl_b
    cpvt = list(csv.DictReader((PROJ / "data" / "sky130_comp_wc_pvt.csv").open()))
    assert len(cpvt) == 4 and all(int(r["resolved_count"]) >= 10 for r in cpvt)
    cmc = list(csv.DictReader((PROJ / "data" / "sky130_comp_wc_mc.csv").open()))
    assert len(cmc) == 100
    erbw = list(csv.DictReader((PROJ / "data" / "erbw_sweep.csv").open()))
    assert len(erbw) >= 6
    tn = list(csv.DictReader((PROJ / "data" / "sky130_tran_noise_metrics.csv").open()))
    assert float(tn[1]["delta_floor_db"]) > 20.0
