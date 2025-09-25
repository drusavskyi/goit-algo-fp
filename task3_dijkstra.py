from typing import Dict, List, Tuple
import heapq

Graph = Dict[str, List[Tuple[str, float]]]

def dijkstra(g: Graph, start: str) -> Dict[str, float]:
    dist = {v: float("inf") for v in g}
    dist[start] = 0.0
    pq = [(0.0, start)]  # (distance, vertex)
    while pq:
        d,u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        for v,w in g[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq,(nd,v))
    return dist

if __name__ == "__main__":
    g: Graph = {
        "A": [("B",7),("C",9),("F",14)],
        "B": [("A",7),("C",10),("D",15)],
        "C": [("A",9),("B",10),("D",11),("F",2)],
        "D": [("B",15),("C",11),("E",6)],
        "E": [("D",6),("F",9)],
        "F": [("A",14),("C",2),("E",9)]
    }
    print(dijkstra(g, "A"))
