#!/usr/bin/env python
import itertools

import aoc.utils.data


def most_often(lines: list[int]) -> list[int]:
    counts = {}
    for num in lines:
        if num not in counts:
            counts[num] = 0
        counts[num] += 1
    return sorted(counts, key=counts.get, reverse=True)  # type: ignore


def least_often(lines: list[int]) -> list[int]:
    counts = {}
    for num in lines:
        if num not in counts:
            counts[num] = 0
        counts[num] += 1
    return sorted(counts, key=counts.get)  # type: ignore


def part1() -> int:
    lines = aoc.utils.data.day_input_ints(1)
    lines = list(itertools.chain.from_iterable(lines))
    most = most_often(lines)
    return most[0] * most[1] * most[2]


def part2() -> int:
    lines = aoc.utils.data.day_input_ints(1)
    lines = list(itertools.chain.from_iterable(lines))
    least = least_often(lines)
    return least[0] * least[1] * least[2]


def main() -> None:
    lines = ['day01:']
    p1 = part1()
    lines.append(f'part 1: {p1}')
    p2 = part2()
    lines.append(f'part 2: {p2}')
    print('\n  '.join(lines))


if __name__ == '__main__':
    main()
