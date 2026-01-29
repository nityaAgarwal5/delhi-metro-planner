# ================== METRO DATA ==================

LINES = {
    "Red": [
        "Rithala", "Rohini West", "Rohini East", "Pitampura", "Kohat Enclave",
        "Netaji Subhash Place", "Keshav Puram", "Kanhaiya Nagar", "Inderlok",
        "Shastri Nagar", "Pratap Nagar", "Pul Bangash", "Tis Hazari",
        "Kashmere Gate", "Shastri Park", "Seelampur", "Welcome", "Shahdara",
        "Mansarovar Park", "Jhilmil", "Dilshad Garden", "Shaheed Nagar",
        "Raj Bagh", "Major Mohit Sharma", "Shyam Park", "Mohan Nagar",
        "Arthala", "Hindon River", "Shaheed Sthal"
    ],

    "Yellow": [
        "Samaypur Badli", "Rohini Sector 18", "Haiderpur Badli Mor",
        "Jahangirpuri", "Adarsh Nagar", "Azadpur", "Model Town", "GTB Nagar",
        "Vishwavidyalaya", "Vidhan Sabha", "Civil Lines", "Kashmere Gate",
        "Chandni Chowk", "Chawri Bazar", "New Delhi", "Rajiv Chowk",
        "Patel Chowk", "Central Secretariat", "Udyog Bhawan",
        "Lok Kalyan Marg", "Jor Bagh", "INA", "AIIMS", "Green Park",
        "Hauz Khas", "Malviya Nagar", "Saket", "Qutub Minar", "Chhatarpur",
        "Sultanpur", "Ghitorni", "Arjan Garh", "Guru Dronacharya",
        "Sikandarpur", "MG Road", "IFFCO Chowk", "Huda City Centre"
    ],

    "Blue": [
        "Dwarka Sector 21", "Dwarka Sector 8", "Dwarka Sector 9",
        "Dwarka Sector 10", "Dwarka Sector 11", "Dwarka Sector 12",
        "Dwarka Sector 13", "Dwarka Sector 14", "Dwarka", "Dwarka Mor",
        "Nawada", "Uttam Nagar West", "Uttam Nagar East", "Janakpuri West",
        "Janakpuri East", "Tilak Nagar", "Subhash Nagar", "Tagore Garden",
        "Rajouri Garden", "Ramesh Nagar", "Moti Nagar", "Kirti Nagar",
        "Shadipur", "Patel Nagar", "Rajendra Place", "Karol Bagh",
        "Jhandewalan", "RK Ashram Marg", "Rajiv Chowk",
        "Barakhamba Road", "Mandi House", "Pragati Maidan",
        "Indraprastha", "Yamuna Bank", "Akshardham",
        "Mayur Vihar Phase 1", "Mayur Vihar Extension", "New Ashok Nagar",
        "Noida Sector 15", "Noida Sector 16", "Noida Sector 18",
        "Botanical Garden", "Golf Course", "Noida City Centre"
    ],
    "Green": [
        "Inderlok", "Ashok Park Main", "Punjabi Bagh", "Shivaji Park",
        "Madipur", "Paschim Vihar East", "Paschim Vihar West",
        "Peera Garhi", "Udyog Nagar", "Maharaja Surajmal Stadium",
        "Nangloi", "Nangloi Railway Station", "Rajdhani Park",
        "Mundka", "Mundka Industrial Area", "Ghevra", "Tikri Kalan",
        "Tikri Border", "Pandit Shree Ram Sharma", "Bahadurgarh City",
        "Brigadier Hoshiyar Singh"
    ],

    "Violet": [
        "Kashmere Gate", "Lal Quila", "Jama Masjid", "Delhi Gate",
        "ITO", "Mandi House", "Janpath", "Central Secretariat",
        "Khan Market", "Jawaharlal Nehru Stadium", "Jangpura",
        "Lajpat Nagar", "Moolchand", "Kailash Colony",
        "Nehru Place", "Kalkaji Mandir", "Govind Puri",
        "Harkesh Nagar Okhla", "Jasola Apollo", "Sarita Vihar",
        "Mohan Estate", "Tughlakabad", "Badarpur Border",
        "Sarai", "NHPC Chowk", "Mewala Maharajpur",
        "Sector 28 Faridabad", "Badkal Mor", "Old Faridabad",
        "Neelam Chowk Ajronda", "Bata Chowk", "Escorts Mujesar",
        "Sant Surdas", "Raja Nahar Singh"
    ],

    "Pink": [
        "Majlis Park", "Azadpur", "Shalimar Bagh", "Netaji Subhash Place",
        "Punjabi Bagh West", "ESI Hospital", "Rajouri Garden",
        "Mayapuri", "Naraina Vihar", "Delhi Cantt",
        "Durgabai Deshmukh South Campus", "Sir Vishweshwaraiah Moti Bagh",
        "Bhikaji Cama Place", "Sarojini Nagar", "INA",
        "South Extension", "Lajpat Nagar", "Vinobapuri",
        "Ashram", "Hazrat Nizamuddin", "Mayur Vihar Phase 1",
        "Mayur Vihar Pocket 1", "Trilokpuri Sanjay Lake",
        "East Vinod Nagar", "Mandawali West Vinod Nagar",
        "IP Extension", "Anand Vihar ISBT", "Karkarduma",
        "Karkarduma Court", "Krishna Nagar", "East Azad Nagar",
        "Welcome", "Jaffrabad", "Maujpur Babarpur",
        "Gokulpuri", "Johri Enclave", "Shiv Vihar"
    ],

    "Magenta": [
        "Botanical Garden", "Okhla Bird Sanctuary", "Kalindi Kunj",
        "Jasola Vihar Shaheen Bagh", "Okhla NSIC",
        "Sukhdev Vihar", "Jamia Millia Islamia",
        "Okhla Vihar", "Jasola Apollo",
        "South Delhi Campus", "IIT Delhi",
        "Hauz Khas", "Panchsheel Park", "Chirag Delhi",
        "Greater Kailash", "Nehru Enclave", "Kalkaji Mandir",
        "Okhla Phase 1", "Okhla Phase 2", "Okhla Phase 3"
    ]

}

# ================== STATION → LINES ==================

def build_station_lines(lines):
    station_lines = {}
    for line, stations in lines.items():
        for station in stations:
            station_lines.setdefault(station, []).append(line)
    return station_lines


STATION_LINES = build_station_lines(LINES)

# ================== GRAPH BUILD ==================

def build_graph_from_lines(lines, default_weight=2):
    graph = {}
    for stations in lines.values():
        for i in range(len(stations) - 1):
            u, v = stations[i], stations[i + 1]
            graph.setdefault(u, {})[v] = default_weight
            graph.setdefault(v, {})[u] = default_weight
    return graph


GRAPH = build_graph_from_lines(LINES)

# ================== LINE COLORS ==================

LINE_COLORS = {
    "Red": "#d32f2f",
    "Yellow": "#ffd400",
    "Blue": "#0052cc",
    "Green": "#2e7d32",
    "Violet": "#7b1fa2",
    "Pink": "#ec407a",
    "Magenta": "#c2185b",
    "Orange": "#ef6c00",
    "Grey": "#616161"
}

# ================== DIJKSTRA ==================

import heapq

INTERCHANGE_PENALTY = 5


# def dijkstra(graph, start, end):
#     pq = [(0, start, None, [start])]
#     dist = {node: float("inf") for node in graph}
#     dist[start] = 0

#     while pq:
#         cost, node, prev_line, path = heapq.heappop(pq)

#         if node == end:
#             return path, cost

#         if cost > dist[node]:
#             continue

#         for neigh, weight in graph[node].items():
#             for line in STATION_LINES[neigh]:
#                 penalty = 0
#                 if prev_line and prev_line != line:
#                     penalty = INTERCHANGE_PENALTY

#                 new_cost = cost + weight + penalty
#                 if new_cost < dist[neigh]:
#                     dist[neigh] = new_cost
#                     heapq.heappush(pq, (new_cost, neigh, line, path + [neigh]))

#     return [], float("inf")
def dijkstra(graph, start, end=None, return_all=False):
    import heapq

    dist = {node: float("inf") for node in graph}
    parent = {}
    dist[start] = 0

    pq = [(0, start)]

    while pq:
        d, u = heapq.heappop(pq)

        if d > dist[u]:
            continue

        for v, w in graph[u].items():
            if dist[v] > d + w:
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))

    # 👉 For group journey
    if return_all:
        return dist, parent

    # 👉 For shortest path (existing logic)
    path = []
    curr = end
    while curr != start:
        path.append(curr)
        curr = parent[curr]
    path.append(start)
    path.reverse()

    return path, dist[end]

