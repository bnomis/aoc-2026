#!/usr/bin/env python
import collections
import heapq

import aoc.utils.data

"""
4--9--2
|  |  |
1--6--5
|  |  |
3--8--7


3--1--4
|  |  |
8  6  9
|  |  |
7--5--2


   11,20  12,20

4--1--3
|  |  |
9--6--8
|  |  |
2--5--7

10,22


ID 1 at 11,20
ID 2 at 10,22
ID 3 at 12,20
"""


def dijkstra(graph, start) -> tuple[dict[str, float], dict[str, str]]:
    # Distance dictionary: infinity for everything except the start
    dist: dict[str, float] = {node: float('inf') for node in graph}
    dist[start] = 0

    # Predecessor dictionary (optional, for recovering paths)
    prev: dict[str, str] = {node: '' for node in graph}

    # Priority queue: (distance, node)
    pq = [(0, start)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        # Skip if we already found a better path
        if current_dist > dist[u]:
            continue

        # Relax all neighbors
        for v, weight in graph[u].items():
            new_dist = current_dist + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(pq, (new_dist, v))

    return dist, prev


def dijkstra_to_distances(graph: dict[str, dict[str, int]]) -> dict[str, dict[str, float]]:
    return {node: dijkstra(graph, node)[0] for node in graph}


def distances_to_eccentricities(distances: dict[str, dict[str, float]]) -> dict[str, float]:
    return {node: max(d.values()) for node, d in distances.items()}


def eccentricities_to_radius(eccentricities: dict[str, float]) -> float:
    return min(eccentricities.values())


def radius_to_central_nodes(eccentricities: dict[str, float], radius: float) -> list[str]:
    return [node for node, ecc in eccentricities.items() if ecc == radius]


def lines_to_graph(lines: list[str]) -> dict[str, dict[str, int]]:
    graph: dict[str, dict[str, int]] = collections.defaultdict(dict)
    for line in lines:
        parts = line.split('-')
        tos = parts[1].split(',')
        for to in tos:
            graph[parts[0]][to] = 1
            graph[to][parts[0]] = 1
    return graph


def part1() -> int:
    # lines = aoc.utils.data.day_test_lines(6, 1)
    lines = aoc.utils.data.day_input_lines(6)

    graph = lines_to_graph(lines)
    distances = {node: dijkstra(graph, node)[0] for node in graph}
    eccentricities = distances_to_eccentricities(distances)
    radius = eccentricities_to_radius(eccentricities)
    central_nodes = radius_to_central_nodes(eccentricities, radius)
    if len(central_nodes) > 1:
        print('Multiple central nodes:', central_nodes)
    return int(central_nodes[0])


def part2() -> int:
    return 0


def main() -> None:
    lines = ['day06:']
    p1 = part1()
    lines.append(f'part 1: {p1}')
    p2 = part2()
    lines.append(f'part 2: {p2}')
    print('\n  '.join(lines))


if __name__ == '__main__':
    main()
