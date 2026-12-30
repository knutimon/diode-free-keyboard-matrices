"""Checks every matrix-*.csv: number of pins, number of keys and shortest loop.
A shortest loop of 8 or more means any six keys can be pressed without ghosting.
Run: python3 check.py
"""
import csv, glob
from collections import deque

for name in sorted(glob.glob("matrix-*.csv")):
    rows = list(csv.reader(open(name)))
    graph = {}
    keys = 0
    for row in rows[1:]:
        for col, cell in zip(rows[0][1:], row[1:]):
            if cell.strip():
                keys += 1
                graph.setdefault(row[0], []).append(col)
                graph.setdefault(col, []).append(row[0])
    shortest = float("inf")
    for start in graph:
        dist, parent, queue = {start: 0}, {start: None}, deque([start])
        while queue:
            a = queue.popleft()
            for b in graph[a]:
                if b not in dist:
                    dist[b], parent[b] = dist[a] + 1, a
                    queue.append(b)
                elif parent[a] != b:
                    shortest = min(shortest, dist[a] + dist[b] + 1)
    print(name, "pins", len(graph), "keys", keys, "shortest loop", shortest)
