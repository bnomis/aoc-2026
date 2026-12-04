#!/usr/bin/env python
import itertools
import re

import aoc.utils.data


def build_regex(line: str, choices: list[str]) -> re.Pattern:
    parts = []
    cs = ''.join(choices)
    line_length = len(line)
    i = 0
    while i < line_length:
        if line[i] == '?':
            qlen = 1
            while i + 1 < line_length and line[i + 1] == '?':
                qlen += 1
                i += 1
            parts.append(f'[{cs}]{{{qlen}}}')
        else:
            parts.append(line[i])
        i += 1
    s = ''.join(parts)
    # print(f'Built regex: {s}')
    return re.compile(s)


def line_to_instruction_count(line: str) -> int:
    counts = {}
    sorted_line = sorted(line)
    unique_keys = []
    for k, g in itertools.groupby(sorted_line):
        counts[k] = len(list(g))
        unique_keys.append(k)
    if len(unique_keys) == 1 and '?' in unique_keys:
        return 1
    if len(unique_keys) == 2 and '?' in unique_keys:
        return 1

    choices = [k for k in unique_keys if k != '?']
    line_length = len(line)
    regex = build_regex(line, choices)
    length = len(choices)
    found = False
    while not found:
        # print(f'Trying length: {length}')
        for seq in itertools.product(choices, repeat=length):
            candidate = ''.join(seq)
            # print(candidate)
            while len(candidate) < line_length:
                candidate += ''.join(seq)
            result = regex.match(candidate)
            if result:
                found = True
                return length
        length += 1
    return -1


def period(line: str) -> int:
    line_length = len(line)
    for chunk_size in range(1, line_length):
        parts = []
        for i in range(0, line_length, chunk_size):
            parts.append(line[i : i + chunk_size])
        if all(len(set(c) - {'?'}) <= 1 for c in itertools.zip_longest(*parts, fillvalue='?')):
            return chunk_size
    return line_length


def part1() -> int:
    total = 0
    # lines = aoc.utils.data.day_test_lines(4, 1)
    lines = aoc.utils.data.day_input_lines(4)
    for line in lines:
        # print(f'Processing line: {line}')
        count = line_to_instruction_count(line)
        total += count
        # print(f'Line: {line}, Count: {count}')
    return total


def part2() -> int:
    # lines = aoc.utils.data.day_test_lines(4, 2)
    lines = aoc.utils.data.day_input_lines(4)
    line = ''.join(lines)
    count = period(line)
    return count


def main() -> None:
    lines = ['day04:']
    p1 = part1()
    lines.append(f'part 1: {p1}')
    p2 = part2()
    lines.append(f'part 2: {p2}')
    print('\n  '.join(lines))


if __name__ == '__main__':
    main()
