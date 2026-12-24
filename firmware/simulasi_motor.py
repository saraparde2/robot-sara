"""Simulasi kendali kecepatan motor DC memakai PID.

Motor dimodelkan sebagai sistem orde satu:
    tau * d(kecepatan)/dt = gain * tegangan - kecepatan
"""
from pid import PID

# Parameter PID
KP = 0.2
KI = 0.5
KD = 0.0

# Parameter motor dan simulasi
GAIN = 10.0       # rad/s per volt
TAU = 0.5         # detik
V_MAKS = 12.0     # volt
SETPOINT = 100.0  # rad/s
DT = 0.01         # detik
DURASI = 8.0      # detik


def simulasi():
    pid = PID(KP, KI, KD, out_min=-V_MAKS, out_max=V_MAKS)
    kecepatan = 0.0
    riwayat = []
    for _ in range(round(DURASI / DT)):
        tegangan = pid.update(SETPOINT, kecepatan, DT)
        kecepatan += (GAIN * tegangan - kecepatan) / TAU * DT
        riwayat.append(kecepatan)
    return riwayat


if __name__ == "__main__":
    riwayat = simulasi()
    print(f"Kp={KP} Ki={KI} Kd={KD}, setpoint={SETPOINT:.1f} rad/s")
    for detik in (1, 2, 4, 8):
        print(f"t={detik} s  kecepatan={riwayat[round(detik / DT) - 1]:6.1f} rad/s")
    overshoot = max(0.0, (max(riwayat) - SETPOINT) / SETPOINT * 100)
    print(f"Overshoot: {overshoot:.1f} %")
