from flask import Flask, render_template, request
from flask import jsonify
# from flask import jsonify
import math

# 👉 Import everything from metro_data.py
from metro_data import GRAPH, STATION_LINES, LINE_COLORS, dijkstra

app = Flask(__name__)

# -------- Load Graph & Stations --------
graph = GRAPH
stations = sorted(graph.keys())

@app.route("/")
def home():
    return render_template("home.html")

# -------- Routes --------
@app.route("/shortest", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        src = request.form.get("source")
        dest = request.form.get("destination")

        # Same source & destination
        if src == dest:
            return render_template(
                "result.html",
                path=[src],
                distance=0,
                stations=stations,
                station_line=STATION_LINES,
                line_colors=LINE_COLORS,
                error="Source and destination are the same"
            )

        # ---- DIJKSTRA CALL ----
        path, distance = dijkstra(graph, src, dest)

        return render_template(
            "result.html",
            path=path,
            distance=distance,
            stations=stations,
            station_line=STATION_LINES,
            line_colors=LINE_COLORS,
            error=None
        )

    return render_template(
        "index.html",
        stations=stations
    )

def optimal_meeting_point(graph, sources):
    """
    Finds station minimizing sum of distances from all sources
    sources: list of source stations (2–5)
    """
    # Run dijkstra from each source
    distance_maps = []

    for src in sources:
        dist_map, _ = dijkstra(graph, src, None, return_all=True)
        distance_maps.append(dist_map)

    best_station = None
    min_total_distance = float("inf")

    for station in graph.keys():
        total = 0
        valid = True

        for dist in distance_maps:
            if station not in dist or dist[station] == float("inf"):
                valid = False
                break
            total += dist[station]

        if valid and total < min_total_distance:
            min_total_distance = total
            best_station = station

    return best_station, min_total_distance
# @app.route("/group", methods=["GET", "POST"])
# def group_journey():
#     meeting_point = None
#     total_distance = None
#     sources = []

#     if request.method == "POST":
#         sources = request.form.getlist("sources[]")

#         # Validation
#         if len(sources) < 2 or len(sources) > 5:
#             return render_template(
#                 "group.html",
#                 stations=stations,
#                 error="Please select between 2 and 5 source stations"
#             )

#         meeting_point, total_distance = optimal_meeting_point(graph, sources)

#     return render_template(
#         "group.html",
#         stations=stations,
#         meeting_point=meeting_point,
#         total_distance=total_distance,
#         sources=sources,
#         station_line=STATION_LINES,
#         line_colors=LINE_COLORS
#     )

def tsp_dp(stops, dist):
    n = len(stops)
    dp = [[math.inf] * n for _ in range(1 << n)]
    parent = [[-1] * n for _ in range(1 << n)]

    dp[1][0] = 0  # start from stops[0]

    for mask in range(1 << n):
        for u in range(n):
            if not (mask & (1 << u)):
                continue
            for v in range(n):
                if mask & (1 << v):
                    continue
                new_mask = mask | (1 << v)
                new_cost = dp[mask][u] + dist[stops[u]][stops[v]]
                if new_cost < dp[new_mask][v]:
                    dp[new_mask][v] = new_cost
                    parent[new_mask][v] = u

    # reconstruct path
    mask = (1 << n) - 1
    last = min(range(n), key=lambda i: dp[mask][i])
    cost = dp[mask][last]

    path = []
    while last != -1:
        path.append(stops[last])
        prev = parent[mask][last]
        mask ^= (1 << last)
        last = prev

    path.reverse()
    return path, cost


@app.route("/group", methods=["GET", "POST"])
def group_journey():
    if request.method == "POST":
        sources = list(dict.fromkeys(request.form.getlist("sources[]")))

        if len(sources) < 2 or len(sources) > 5:
            return jsonify({
                "error": "Please select between 2 and 5 distinct source stations"
            })

        meeting_point, total_distance = optimal_meeting_point(graph, sources)

        return jsonify({
            "meeting_point": meeting_point,
            "total_distance": total_distance
        })

    return render_template(
        "group.html",
        stations=stations
    )
@app.route("/tsp", methods=["GET", "POST"])
def tsp():
    if request.method == "POST":
        stops = list(dict.fromkeys(request.form.getlist("stops[]")))

        if len(stops) < 2:
            return jsonify({"error": "Select at least 2 stops"})
        if len(stops) > 6:
            return jsonify({"error": "Maximum 6 stops allowed"})

        # distance matrix
        dist_map = {}
        for s in stops:
            dist_map[s], _ = dijkstra(graph, s, None, return_all=True)

        path, total_distance = tsp_dp(stops, dist_map)

        return jsonify({
            "path": path,
            "total_distance": total_distance
        })

    return render_template("tsp.html", stations=stations)
@app.route("/map")
def metro_map():
    return render_template("map.html")




if __name__ == "__main__":
    # app.run(debug=True)
    app.run()
