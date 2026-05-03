from collections import deque

class GraphEdgeSet:
    def __init__(self):
        self.edges = set()

    def add_edge(self, u, v):
        # graph tidak berarah
        self.edges.add((u, v))
        self.edges.add((v, u))

    def get_adjacent(self, node):
        # cari semua node yang terhubung langsung
        adj = []
        for (a, b) in self.edges:
            if a == node:
                adj.append(b)
        return adj

    def bfs(self, start):
        visited = set([start])
        queue = deque([start])
        traversal_order = []
        level = {start: 0}

        while queue:
            current = queue.popleft()
            traversal_order.append(current)

            for neighbor in self.get_adjacent(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    level[neighbor] = level[current] + 1
                    queue.append(neighbor)

        return traversal_order, level


graph = GraphEdgeSet()

graph.add_edge("London Waterloo", "Clapham Junction")
graph.add_edge("London Waterloo", "Vauxhall")
graph.add_edge("Vauxhall", "Clapham Junction")
graph.add_edge("Clapham Junction", "Wimbledon")
graph.add_edge("Wimbledon", "Raynes Park")

start_station = "London Waterloo"

traversal, level = graph.bfs(start_station)

# stasiun adjacent
adjacent_stations = graph.get_adjacent(start_station)

# mencari rute terjauh
farthest_station = max(level, key=level.get)
farthest_distance = level[farthest_station]

print(" LAPORAN PRAKTIKUM GRAPH ")
print(f"Stasiun Awal: {start_station}")
print()

print("Stasiun yang langsung terhubung (Adjacent):")
for s in adjacent_stations:
    print(" -", s)
print("Jumlah:", len(adjacent_stations))
print()

print("Hasil Traversal BFS:")
for s in traversal:
    print(" -", s)
print()

print("Rute terjauh yang bisa dijangkau:")
print(f" - Stasiun: {farthest_station}")
print(f" - Level BFS: {farthest_distance}")
print()

print(" TIME COMPLEXITY (Edge Set + BFS) ")
print("Checking Edge                : O(1)")
print("Finding Adjacent Vertices    : O(E)")
print("Traversing (BFS)             : O(V × E)")
