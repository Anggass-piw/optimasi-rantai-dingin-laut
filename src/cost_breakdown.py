"""Rincian biaya rute rantai dingin: bahan bakar, penanganan, dan susut mutu ikan."""
from pathlib import Path
import pandas as pd
from vrp_time_windows import solve_vrptw, load_nodes
from spoilage_kinetics import spoilage_fraction

ROOT = Path(__file__).resolve().parents[1]
FUEL_COST_PER_KM = 28000.0     # rupiah (truk berpendingin)
FISH_PRICE_PER_KG = 35000.0
SHELF_LOSS_RATE = 0.35         # bagian nilai yang hilang bila kualitas habis


def build_breakdown(res=None):
    if res is None:
        res = solve_vrptw()
    nodes = res["nodes"]; rows = []
    for r in res["routes"]:
        seq, times = r["nodes"], r["times"]
        km = sum(res["distance_matrix"][seq[k], seq[k + 1]] for k in range(len(seq) - 1))
        handling = float(nodes.loc[seq[1:], "handling_cost"].sum())
        fuel = km * FUEL_COST_PER_KM
        temp = float(nodes.loc[0, "temp_c"])
        # waktu transit kumulatif (jam); kualitas turun sesuai suhu penyimpanan
        start = times[0]
        spoilage_value = 0.0
        for k in range(1, len(seq)):
            node = seq[k]
            transit_h = (times[k] - start) / 60.0
            loss_frac = spoilage_fraction(temp, transit_h) * SHELF_LOSS_RATE
            spoilage_value += nodes.loc[node, "demand_ton"] * 1000 * FISH_PRICE_PER_KG * loss_frac
        total = fuel + handling + spoilage_value
        rows.append({"truk": r["truk"], "jarak_km": round(km, 1), "bbm_rp": round(fuel), "handling_rp": round(handling),
                     "susut_rp": round(spoilage_value), "total_rp": round(total)})
    df = pd.DataFrame(rows)
    return df, res


if __name__ == "__main__":
    df, res = build_breakdown()
    print(df.to_string(index=False))
    print("total biaya (Rp):", f"{df['total_rp'].sum():,.0f}".replace(",", "."))
