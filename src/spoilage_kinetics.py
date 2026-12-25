"""Kinetika kerusakan hasil laut (model Q10) selama rantai dingin."""
import numpy as np

Q10 = 2.5
SHELF_LIFE_REF_DAYS = 12.0  # umur simpan ikan pada 0 C


def shelf_life_days(temp_c=0.0, ref_temp_c=0.0):
    return SHELF_LIFE_REF_DAYS / (Q10 ** ((float(temp_c) - ref_temp_c) / 10.0))


def quality_remaining(initial_quality, temp_c, duration_hours):
    """Kualitas tersisa (0-1) setelah disimpan duration_hours pada suhu temp_c."""
    life_h = shelf_life_days(temp_c) * 24.0
    return float(np.clip(initial_quality * (1.0 - duration_hours / life_h), 0.0, 1.0))


def spoilage_fraction(temp_c, duration_hours):
    return float(1.0 - quality_remaining(1.0, temp_c, duration_hours))


def value_loss_value(quantity_ton, price_rp_per_kg, temp_c, duration_hours):
    frac = spoilage_fraction(temp_c, duration_hours)
    return {"spoilage_fraction": round(frac, 3), "loss_kg": round(quantity_ton * 1000 * frac, 1),
            "loss_rp": round(quantity_ton * 1000 * frac * price_rp_per_kg, 0)}


if __name__ == "__main__":
    for temp in (0, 4, 10):
        print("suhu", temp, "C | umur simpan (hari):", round(shelf_life_days(temp), 1),
              "| susut 24 jam:", round(spoilage_fraction(temp, 24), 3))
