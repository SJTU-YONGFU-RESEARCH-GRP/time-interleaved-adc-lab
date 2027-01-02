"""Verification test suite for Law, Hurst & Lewis (IEEE JSSC Oct. 2010, ieee5584969)."""
from __future__ import annotations
import csv, sys
from pathlib import Path
import numpy as np

PROJ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJ / "src"))
import ti4_cal_law2010 as m


def test_calibration_ablation_gains() -> None:
    r_none = m.simulate_ti4_law2010(fin_hz=8.7e6, cal_level="none")
    r_full = m.simulate_ti4_law2010(fin_hz=8.7e6, cal_level="full")
    assert r_full["sndr_db"] > r_none["sndr_db"] + 8.0
    assert r_full["sfdr_db"] > r_none["sfdr_db"] + 10.0
    assert r_full["sndr_db"] > 58.0


def test_pairwise_detector_zero_bias_at_zero_skew() -> None:
    t = np.arange(4096) / 160e6
    x = np.sin(2 * np.pi * 8.7e6 * t)
    s0 = m.pairwise_timing_detector_sigma2(x[0::4], x[1::4], x[2::4])
    assert abs(s0) < 0.05


def test_closed_loop_sky130_rtl_calibration() -> None:
    with (PROJ / "data/sky130_dc_linearity.csv").open() as f:
        rows = list(csv.DictReader(f))
    inl_b = max(abs(float(r["inl_before_lsb"])) for r in rows)
    inl_a = max(abs(float(r["inl_after_lsb"])) for r in rows)
    assert inl_b > 5.0
    assert inl_a < inl_b * 0.25  # real >4x INL improvement from Sky130+RTL closed-loop cal
    with (PROJ / "data/rtl_cal_verify.csv").open() as f:
        vrows = list(csv.DictReader(f))
    assert all(int(r["bit_exact"]) == 1 for r in vrows)


def test_spectre_pvt_mc_and_tran_noise() -> None:
    with (PROJ / "data/sky130_comp_wc_pvt.csv").open() as f:
        pvt = {r["corner"]: r for r in csv.DictReader(f)}
    assert set(pvt.keys()) == {"TT", "SS", "FF", "LV"}
    assert int(pvt["TT"]["resolved_count"]) == 12
    with (PROJ / "data/sky130_comp_wc_mc.csv").open() as f:
        assert len(list(csv.DictReader(f))) == 100
    with (PROJ / "data/sky130_tran_noise_metrics.csv").open() as f:
        tn = list(csv.DictReader(f))
    assert float(tn[1]["noise_floor_db"]) > float(tn[0]["noise_floor_db"])
