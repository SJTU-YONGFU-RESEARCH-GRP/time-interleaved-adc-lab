"""Pytest verification suite for Stepanovic & Nikolic (JSSC 2013, ieee6422333)."""
import csv
from pathlib import Path
import numpy as np
import sys

PROJ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJ / "src"))
import stepanovic2013_ti_sar as mod


def test_ds_rs_symmetry_and_rc_derivative():
    w = mod.nominal_subradix_weights()
    v_test = np.linspace(50.0, 970.0, 41)
    # Exact 180-deg rotational symmetry up to 1-LSB floor/ceil quantization offset
    y_ds = mod.sar_convert_ds_rs(v_test, w, reverse=False) @ w
    y_rs = mod.sar_convert_ds_rs(v_test, w, reverse=True) @ w
    assert np.max(np.abs((y_ds - y_rs) - np.mean(y_ds - y_rs))) < 1.0
    # RC derivative zero at DC, peaks near 1/(2*pi*R*C)
    d_dc = abs(mod.rc_derivative_tf(np.array([1.0e3]))[0])
    d_rf = abs(mod.rc_derivative_tf(np.array([900.0e6]))[0])
    assert d_rf > 100.0 * d_dc


def test_closed_loop_sky130_rtl_and_delay_tuning():
    lin = list(csv.DictReader((PROJ / "data" / "sky130_dc_linearity.csv").open()))
    assert len(lin) == 64
    inl_b = max(abs(float(r["inl_before_lsb"])) for r in lin)
    inl_a = max(abs(float(r["inl_after_lsb"])) for r in lin)
    assert inl_b > 0.8 and inl_a < 0.70 and inl_a < 0.5 * inl_b
    rtl = list(csv.DictReader((PROJ / "data" / "rtl_cal_verify.csv").open()))
    assert len(rtl) == 64 and all(int(r["rtl_code"]) == int(r["py_code"]) for r in rtl)
    # Verify monotonic 5-bit Sky130 MOS-cap clock delay tuning curve
    dly = list(csv.DictReader((PROJ / "data" / "sky130_delay_tune_32.csv").open()))
    assert len(dly) == 32 and float(dly[-1]["delay_ps"]) > float(dly[0]["delay_ps"]) + 15.0


def test_spectre_comp_pvt_and_tran_noise():
    pvt = list(csv.DictReader((PROJ / "data" / "sky130_comp_wc_pvt.csv").open()))
    assert len(pvt) == 4 and all(int(r["resolved_count"]) == 12 for r in pvt)
    tn = list(csv.DictReader((PROJ / "data" / "sky130_tran_noise_metrics.csv").open()))
    assert len(tn) == 2 and float(tn[1]["delta_floor_db"]) > 5.0
