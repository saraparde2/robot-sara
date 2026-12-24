"""Pengendali PID sederhana untuk kecepatan motor."""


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

        # I: jumlah error dari waktu ke waktu
        self.integral += error * dt

        # D: laju perubahan error (0 pada pemanggilan pertama)
        if self.error_lama is None:
            turunan = 0.0
        else:
            turunan = (error - self.error_lama) / dt
        self.error_lama = error

        keluaran = self.kp * error + self.ki * self.integral + self.kd * turunan

        # Batasi keluaran sesuai kemampuan aktuator
        return max(self.out_min, min(self.out_max, keluaran))
