#!/usr/bin/env python
import collections
import heapq

import numpy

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

Nets can be rotated and flipped

corners have two connections

c-
|

edge vertex have three connections

-e-
 |

inner vertex have four connections

 |
-i-
 |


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


def reconstruct_path(prev, start, end) -> list[str] | None:
    """Recover the actual path from start to end using the prev dictionary."""
    path = []
    current = end
    while current:
        path.append(current)
        current = prev[current]
    path.reverse()

    # If the path doesn't start at `start`, there is no path
    if path[0] != start:
        return None
    return path


def lines_to_graph(lines: list[str]) -> dict[str, dict[str, int]]:
    graph: dict[str, dict[str, int]] = collections.defaultdict(dict)
    for line in lines:
        parts = line.split('-')
        tos = parts[1].split(',')
        for to in tos:
            graph[parts[0]][to] = 1
            graph[to][parts[0]] = 1
    return graph


def graph_to_pieces(graph: dict[str, dict[str, int]]) -> tuple[dict[str, dict[str, int]], dict[str, dict[str, int]], dict[str, dict[str, int]]]:
    corners = {}
    edges = {}
    inners = {}
    for k, v in graph.items():
        connection_length = len(v)
        if connection_length == 2:
            corners[k] = v
        elif connection_length == 3:
            edges[k] = v
        elif connection_length == 4:
            inners[k] = v
        else:
            raise Exception(f'Impossible number of connections: {connection_length}')
    return corners, edges, inners


def corner_distances(distances: dict[str, dict[str, float]], corners: dict[str, dict[str, int]], corner: str) -> dict[str, float]:
    cdistances = {}
    for k in corners:
        if k == corner:
            continue
        cdistances[k] = distances[corner][k]
    return cdistances


def corners_by_distance(distances: dict[str, dict[str, float]], corners: dict[str, dict[str, int]], corner: str) -> list[str]:
    cdistances = corner_distances(distances, corners, corner)
    keys = cdistances.keys()
    sorted_keys = sorted(keys, key=lambda k: cdistances[k])
    return sorted_keys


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


def part2() -> str:
    # lines = aoc.utils.data.day_test_lines(6, 1)
    lines = aoc.utils.data.day_input_lines(6)

    graph = lines_to_graph(lines)
    distances = {}
    prevs = {}
    for node in graph:
        dist, prev = dijkstra(graph, node)
        distances[node] = dist
        prevs[node] = prev

    corners, edges, inners = graph_to_pieces(graph)
    if len(corners) != 4:
        raise Exception(f'Expected 4 corners, found {len(corners)}')
    corner_list = list(corners.keys())
    first_corner = corner_list[0]
    sorted_corners = corners_by_distance(distances, corners, first_corner)
    if len(sorted_corners) != 3:
        raise Exception(f'Expected 3 other corners, found {len(sorted_corners)}')
    second_corner = sorted_corners[0]
    third_corner = sorted_corners[1]
    fourth_corner = sorted_corners[2]
    width = int(distances[first_corner][second_corner]) + 1
    height = int(distances[first_corner][third_corner]) + 1
    # print(f'Width: {width}, Height: {height}')
    path_to_second_corner = reconstruct_path(prevs[first_corner], first_corner, second_corner)
    if path_to_second_corner is None:
        raise Exception(f'No path found from {first_corner} to {second_corner}')
    # print('Path to second corner:', path_to_second_corner)
    path_to_third_corner = reconstruct_path(prevs[first_corner], first_corner, third_corner)
    if path_to_third_corner is None:
        raise Exception(f'No path found from {first_corner} to {third_corner}')
    # print('Path to third corner:', path_to_third_corner)
    path_to_fourth_corner = reconstruct_path(prevs[first_corner], first_corner, fourth_corner)
    if path_to_fourth_corner is None:
        raise Exception(f'No path found from {first_corner} to {fourth_corner}')
    # print('Path to fourth corner:', path_to_fourth_corner)

    # make grid/matrix
    placed = set()
    matrix = numpy.full((height, width), fill_value='-', dtype=object)
    for i, k in enumerate(path_to_second_corner):
        # print(f'Placing {k} at (0, {i})')
        matrix[0, i] = k
        placed.add(k)
    for i, k in enumerate(path_to_third_corner):
        # print(f'Placing {k} at ({i}, 0)')
        matrix[i, 0] = k
        placed.add(k)
    path_from_third_to_forth_corner = reconstruct_path(prevs[third_corner], third_corner, fourth_corner)
    if path_from_third_to_forth_corner is None:
        raise Exception(f'No path found from {third_corner} to {fourth_corner}')
    # print('Path from third to fourth corner:', path_from_third_to_forth_corner)
    for i, k in enumerate(path_from_third_to_forth_corner):
        # print(f'Placing {k} at ({height - 1}, {i})')
        matrix[height - 1, i] = k
        placed.add(k)
    path_from_second_to_fourth_corner = reconstruct_path(prevs[second_corner], second_corner, fourth_corner)
    if path_from_second_to_fourth_corner is None:
        raise Exception(f'No path found from {second_corner} to {fourth_corner}')
    # print('Path from second to fourth corner:', path_from_second_to_fourth_corner)
    for i, k in enumerate(path_from_second_to_fourth_corner):
        # print(f'Placing {k} at ({i}, {width - 1})')
        matrix[i, width - 1] = k
        placed.add(k)
    # print(matrix)

    # fill in the inner part of the matrix
    for row in range(1, height - 1):
        for col in range(1, width - 1):
            if matrix[row, col] == '-':
                left = matrix[row, col - 1]
                top = matrix[row - 1, col]
                left_set = set(graph[left].keys())
                top_set = set(graph[top].keys())
                common = left_set & top_set
                common = common - placed
                # print(f'Common neighbors for left {left} and top {top}: {common}')
                if common:
                    value = common.pop()
                    matrix[row, col] = value
                    # print(f'Placing {value} at ({row}, {col})')
                    placed.add(value)
                else:
                    matrix[row, col] = '?'
    # print(matrix)
    # ID 1 at 11,20
    # ID 2 at 10,22
    # ID 3 at 12,20
    # d1 = numpy.array([11, 20])
    # d2 = numpy.array([10, 22])
    # d3 = numpy.array([12, 20])
    # ID 1 at 47,30
    # ID 2 at 29,59
    # ID 3 at 56,35
    d1 = numpy.array([47, 30])
    d2 = numpy.array([29, 59])
    d3 = numpy.array([56, 35])
    deltas = {
        '1-2': d1 - d2,
        '1-3': d1 - d3,
        '2-3': d2 - d3,
    }
    # target = '7
    target = '2026'
    # print(deltas)
    found = False
    flips = 0
    while not found:
        rotations = 0
        while not found:
            l1 = numpy.array(numpy.argwhere(matrix == '1')[0])
            l2 = numpy.array(numpy.argwhere(matrix == '2')[0])
            l3 = numpy.array(numpy.argwhere(matrix == '3')[0])
            if numpy.array_equal(l1 - l2, deltas['1-2']) and numpy.array_equal(l1 - l3, deltas['1-3']) and numpy.array_equal(l2 - l3, deltas['2-3']):
                lt = numpy.array(numpy.argwhere(matrix == target)[0])
                # print(f'{target} is at {lt}')
                delta_to_1 = lt - l1
                dt = d1 + delta_to_1
                # print(f'Calculated position for {target}: {dt}')
                found = True
                return f'{dt[0]},{dt[1]}'
                break

            matrix = numpy.rot90(matrix, k=-1)
            rotations += 1
            if rotations == 4:
                break
        if found or flips > 0:
            break
        matrix = numpy.fliplr(matrix)
        flips += 1
    if not found:
        raise Exception('Could not find the correct orientation for the matrix')
    return '0'


def main() -> None:
    lines = ['day06:']
    p1 = part1()
    lines.append(f'part 1: {p1}')
    p2 = part2()
    lines.append(f'part 2: {p2}')
    print('\n  '.join(lines))


if __name__ == '__main__':
    main()
