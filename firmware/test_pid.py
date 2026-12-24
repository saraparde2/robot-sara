"""Unit test untuk pengendali PID."""
import pytest

from pid import PID


def test_proporsional():
    pid = PID(kp=2.0, ki=0.0, kd=0.0, out_min=-100, out_max=100)
    assert pid.update(setpoint=10, terukur=4, dt=0.1) == pytest.approx(12.0)


def test_integral_menjumlahkan_error():
    pid = PID(kp=0.0, ki=1.0, kd=0.0, out_min=-100, out_max=100)
    pid.update(setpoint=10, terukur=0, dt=0.1)
    assert pid.update(setpoint=10, terukur=0, dt=0.1) == pytest.approx(2.0)


def test_keluaran_dibatasi():
    pid = PID(kp=100.0, ki=0.0, kd=0.0, out_min=-12, out_max=12)
    assert pid.update(setpoint=100, terukur=0, dt=0.1) == 12
    assert pid.update(setpoint=-100, terukur=0, dt=0.1) == -12


def test_dt_nol_ditolak():
    pid = PID(kp=1.0, ki=0.0, kd=0.0, out_min=-12, out_max=12)
    with pytest.raises(ValueError):
        pid.update(setpoint=1, terukur=0, dt=0)


def test_anti_windup_integral_dibekukan():
    pid = PID(kp=1.0, ki=1.0, kd=0.0, out_min=-12, out_max=12)
    # Error besar terus-menerus: keluaran mentok di 12
    for _ in range(100):
        assert pid.update(setpoint=100, terukur=0, dt=0.1) == 12
    assert pid.integral == 0.0


def test_anti_windup_cepat_pulih():
    pid = PID(kp=1.0, ki=1.0, kd=0.0, out_min=-12, out_max=12)
    for _ in range(100):
        pid.update(setpoint=100, terukur=0, dt=0.1)
    # Begitu error berbalik arah, keluaran harus langsung ikut berbalik
    assert pid.update(setpoint=100, terukur=105, dt=0.1) < 0
