#!/usr/bin/env python
import itertools
from typing import Callable

import aoc.utils.data


def make_number(num: str) -> Callable[[str], str]:
    # print(f'Creating number function with num: {num}')

    def number(value: str) -> str:
        if value == '0':
            return num
        new_value = value + num
        if len(new_value) < 5:
            return new_value
        return value

    return number


def make_multiplier(factor: str) -> Callable[[str], str]:
    # print(f'Creating multiplier function with factor: {factor}')

    def multiplier(value: str) -> str:
        if value == '0':
            return '0'
        new_value = str(int(value) * int(factor))
        if len(new_value) < 5:
            return new_value
        return value

    return multiplier


def make_divisor(divisor: str) -> Callable[[str], str]:
    # print(f'Creating divisor function with divisor: {divisor}')

    def divider(value: str) -> str:
        if value == '0':
            return '0'
        return str(int(value) // int(divisor))

    return divider


def make_replacer(old: str, new: str) -> Callable[[str], str]:
    # print(f'Creating replacer function with old: {old}, new: {new}')

    def replacer(value: str) -> str:
        return value.replace(old, new)

    return replacer


def make_oct() -> Callable[[str], str]:
    # print('Creating octal function')

    def octal(value: str) -> str:
        if value == '0':
            return '0'
        new_value = oct(int(value))[2:]
        if len(new_value) < 5:
            return new_value
        return value

    return octal


def make_bksp() -> Callable[[str], str]:
    # print('Creating backspace function')

    def bksp(value: str) -> str:
        if value == '0' or len(value) == 1:
            return '0'
        return value[:-1]

    return bksp


def key_to_func(key: str) -> Callable[[str], str]:
    # print(f'Processing key: {key}')
    key_length = len(key)
    if key_length == 3:
        return make_number(key[1])
    if key_length == 4:
        if key[1] == '*':
            return make_multiplier(key[2])
        return make_divisor(key[2])
    if key_length == 5:
        return make_oct()
    if key[1] == 'b':
        return make_bksp()
    return make_replacer(key[1], key[4])


def line_to_keys(line: str) -> list[Callable[[str], str]]:
    keys = []
    for k in line.split():
        keys.append(key_to_func(k))

    return keys


def run_keys(keys: list[Callable[[str], str]], initial_value: str = '0') -> str:
    value = initial_value
    for key in keys:
        value = key(value)
    return value


def keys_to_sequences(keys: list[Callable[[str], str]]) -> list[list[Callable[[str], str]]]:
    num_keys = len(keys)
    indexes = []
    for i in range(num_keys):
        indexes.append(i)
    sequences = []
    # 1 button press
    for k in keys:
        sequences.append([k])
    # 2 button presses
    for s in itertools.product(indexes, repeat=2):
        sequences.append([keys[i] for i in s])
    # 3 button presses
    for s in itertools.product(indexes, repeat=3):
        sequences.append([keys[i] for i in s])
    return sequences


def run_states(keys: list[Callable[[str], str]], states: set[str]) -> set[str]:
    # print(f'Running states with initial states: {states}')
    new_values: set[str] = set()
    for s in states:
        for k in keys:
            new_value = k(s)
            if new_value not in states:
                new_values.add(new_value)
    if len(new_values) == 0:
        return states
    new_states = states.copy()
    new_states.update(new_values)
    # print(f'New states after running: {new_states}')
    return new_states


def make_states(keys: list[Callable[[str], str]]) -> set[str]:
    states = set(['0'])
    new_states = run_states(keys, states)
    while new_states != states:
        states = new_states
        new_states = run_states(keys, states)
    return states


def part1() -> int:
    values = set()
    # lines = aoc.utils.data.day_test_lines(5, 1)
    lines = aoc.utils.data.day_input_lines(5)

    line = lines[0]
    keys = line_to_keys(line)
    sequences = keys_to_sequences(keys)
    for seq in sequences:
        values.add(run_keys(seq))
    # for v in sorted(values):
    #     print(v)
    return sum([int(v) for v in values])


def part2() -> int:
    # lines = aoc.utils.data.day_test_lines(5, 1)
    lines = aoc.utils.data.day_input_lines(5)

    line = lines[0]
    keys = line_to_keys(line)
    states = make_states(keys)
    return sum([int(v) for v in states])


def main() -> None:
    lines = ['day05:']
    p1 = part1()
    lines.append(f'part 1: {p1}')
    p2 = part2()
    lines.append(f'part 2: {p2}')
    print('\n  '.join(lines))


if __name__ == '__main__':
    main()
