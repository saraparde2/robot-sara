"""Pengendali PID sederhana untuk kecepatan motor, dengan anti-windup."""


class PID:
    def __init__(self, kp, ki, kd, out_min, out_max):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min = out_min
        self.out_max = out_max
        self.integral = 0.0
        self.error_lama = None

    def update(self, setpoint, terukur, dt):
        """Hitung keluaran PID. dt adalah selang waktu dalam detik."""
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari 0")

        error = setpoint - terukur

        # D: laju perubahan error (0 pada pemanggilan pertama)
        if self.error_lama is None:
            turunan = 0.0
        else:
            turunan = (error - self.error_lama) / dt
        self.error_lama = error

        # I: calon nilai integral, belum tentu dipakai
        integral_baru = self.integral + error * dt
        keluaran = self.kp * error + self.ki * integral_baru + self.kd * turunan

        # Anti-windup: integral dibekukan bila keluaran sudah mentok
        # dan error masih mendorong ke arah mentok yang sama.
        mentok_atas = keluaran > self.out_max and error > 0
        mentok_bawah = keluaran < self.out_min and error < 0
        if mentok_atas or mentok_bawah:
            keluaran = self.kp * error + self.ki * self.integral + self.kd * turunan
        else:
            self.integral = integral_baru

        # Batasi keluaran sesuai kemampuan aktuator
        return max(self.out_min, min(self.out_max, keluaran))
