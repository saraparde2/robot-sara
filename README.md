# robot-sara

Tugas Praktikum Pendahuluan (Assignment 2) RET502: version control dan CI/CD untuk robotika.
Repositori ini memakai struktur monorepo dan berisi pengendali PID kecepatan motor DC.

Pembuat: Sara Devina Pardede, Teknik Robotika, Politeknik Negeri Batam

## Struktur

| Folder | Isi |
|---|---|
| `hardware/` | Skematik, BOM, tautan CAD (belum diisi) |
| `firmware/` | Low level control: PID, simulasi motor, unit test |
| `ros2_ws/src/` | Paket ROS 2 (belum diisi) |
| `docker/` | Lingkungan build (belum diisi) |
| `docs/` | Dokumentasi (belum diisi) |
| `.github/workflows/` | Pipeline CI |

## Cara menjalankan

```
python firmware/simulasi_motor.py
```

## Cara menguji

```
python -m pip install pytest
python -m pytest firmware -v
```
