#!/usr/bin/env python
import itertools

import aoc.utils.data

slist = ['r', 'o', 'y', 'g', 'b', 'v']
slen = len(slist)
lasts = slen - 1


def nexti(currenti: int) -> int:
    ni = currenti + 1
    if ni > lasts:
        return 0
    return ni


def indexof(current: str) -> int:
    for i in range(slen):
        if slist[i] == current:
            return i
    raise Exception(f'Unknown state {current}')


def distance(current: str, nextc: str) -> int:
    currenti = indexof(current)
    nexti = indexof(nextc)
    if currenti == nexti:
        return slen
    if nexti > currenti:
        return nexti - currenti
    return lasts - currenti + nexti + 1


def build_states() -> dict:
    states = {}
    for i in range(slen):
        current = slist[i]
        states[current] = {}
        for s in slist:
            states[current][s] = distance(current, s)
    return states


def part1() -> int:
    states = build_states()
    lines = aoc.utils.data.day_input_lines(2)
    total = 0
    current = 'r'
    for c in lines[0]:
        total += states[current][c]
        current = c
    return total


def part2() -> int:
    states = build_states()
    distances = {}
    for s in states:
        distances[s] = sorted(states[s], key=states[s].get, reverse=True)

    counts = {}

    # lines = aoc.utils.data.day_test_lines(2, 4)
    lines = aoc.utils.data.day_input_lines(2)

    sorted_line = sorted(lines[0])
    total = 6
    for k, g in itertools.groupby(sorted_line):
        group_len = len(list(g))
        counts[k] = group_len
        total += (group_len - 1) * 6

    available = set(counts.keys())
    seen = set()
    current = 'r'
    for d in distances[current]:
        if d == current:
            continue
        if d not in available:
            continue
        total += states[current][d]
        seen.add(d)
        if seen == available:
            break
        current = d
    return total


def main() -> None:
    lines = ['day02:']
    p1 = part1()
    lines.append(f'part 1: {p1}')
    p2 = part2()
    lines.append(f'part 2: {p2}')
    print('\n  '.join(lines))


if __name__ == '__main__':
    main()
