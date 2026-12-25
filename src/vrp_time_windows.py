"""VRP dengan jendela waktu (VRPTW) untuk distribusi ikan rantai dingin dengan OR-Tools."""
from pathlib import Path
import math
import numpy as np
import pandas as pd
from ortools.constraint_solver import routing_enums_pb2, pywrapcp

ROOT = Path(__file__).resolve().parents[1]


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = np.radians(lat1), np.radians(lat2)
    a = np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(np.radians(lon2 - lon1) / 2) ** 2
    return 2 * r * np.arcsin(np.sqrt(a))


def load_nodes():
    df = pd.read_csv(ROOT / "data/cold_storage_nodes.csv")
    return df


def solve_vrptw(n_vehicles=3, capacity_ton=10.0, speed_kmh=40.0, service_min=20, seed=42):
    df = load_nodes()
    nodes = df.reset_index(drop=True)
    N = len(nodes)
    D = np.zeros((N, N))
    for i in range(N):
        for j in range(N):
            D[i, j] = haversine(nodes.loc[i, "lat"], nodes.loc[i, "lon"], nodes.loc[j, "lat"], nodes.loc[j, "lon"])
    travel = (D / speed_kmh * 60).astype(int)
    manager = pywrapcp.RoutingIndexManager(N, n_vehicles, 0)
    routing = pywrapcp.RoutingModel(manager)

    def time_cb(i, j):
        a, b = manager.IndexToNode(i), manager.IndexToNode(j)
        return int(travel[a, b] + (service_min if b != 0 else 0))

    t_idx = routing.RegisterTransitCallback(time_cb)
    routing.SetArcCostEvaluatorOfAllVehicles(t_idx)
    routing.AddDimension(t_idx, 120, 900, False, "Time")
    time_dim = routing.GetDimensionOrDie("Time")
    for i in range(1, N):
        idx = manager.NodeToIndex(i)
        time_dim.CumulVar(idx).SetRange(int(nodes.loc[i, "window_start_min"]), int(nodes.loc[i, "window_end_min"]))

    def demand_cb(i):
        node = manager.IndexToNode(i)
        return int(nodes.loc[node, "demand_ton"] * 100)

    d_idx = routing.RegisterUnaryTransitCallback(demand_cb)
    routing.AddDimensionWithVehicleCapacity(d_idx, 0, [int(capacity_ton * 100)] * n_vehicles, True, "Capacity")
    params = pywrapcp.DefaultRoutingSearchParameters()
    params.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    params.local_search_metaheuristic = routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
    params.time_limit.FromSeconds(3)
    sol = routing.SolveWithParameters(params)
    if sol is None:
        raise RuntimeError("VRPTW tidak menemukan solusi")
    routes = []
    for v in range(n_vehicles):
        idx = routing.Start(v); seq, times = [], []
        while not routing.IsEnd(idx):
            node = manager.IndexToNode(idx)
            seq.append(node); times.append(sol.Value(time_dim.CumulVar(idx)))
            idx = sol.Value(routing.NextVar(idx))
        if len(seq) > 1:
            load = float(nodes.loc[seq[1:], "demand_ton"].sum()) if len(seq) > 2 else float(nodes.loc[seq[-1], "demand_ton"])
            routes.append({"truk": v + 1, "nodes": seq, "times": times, "load_ton": round(load, 2)})
    return {"nodes": nodes, "routes": routes, "distance_matrix": D, "travel_time": travel}


if __name__ == "__main__":
    res = solve_vrptw()
    for r in res["routes"]:
        names = res["nodes"].loc[r["nodes"], "name"].tolist()
        print(f"Truk {r['truk']} ({r['load_ton']} ton): " + " -> ".join(names))
