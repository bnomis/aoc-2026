#!/usr/bin/env python


import aoc.utils.data
import aoc.utils.forest
import aoc.utils.grid
import aoc.utils.types


def is_tree(grid: list[list[str]], point: aoc.utils.types.Point) -> bool:
    # print(f'Checking {point}')
    value = grid[point.y][point.x] == '#'
    # print(f'{point} is tree: {value}')
    return value


def count_squares(grid: list[list[str]], point: aoc.utils.types.Point) -> int:
    # print(f'Counting squares from {point}')
    count = 0
    grid_width, grid_height = aoc.utils.grid.dimensions(grid)
    for new_x in range(point.x + 1, grid_width):
        dx = new_x - point.x
        if point.y + dx >= grid_height:
            break
        if (
            is_tree(grid, aoc.utils.types.Point(point.x + dx, point.y))
            and is_tree(grid, aoc.utils.types.Point(point.x, point.y + dx))
            and is_tree(grid, aoc.utils.types.Point(point.x + dx, point.y + dx))
        ):
            count += 1
    return count


def part1() -> int:
    # grid = aoc.utils.data.day_test_grid(3, 4)
    grid = aoc.utils.data.day_input_grid(3)
    grid_width, grid_height = aoc.utils.grid.dimensions(grid)
    # print(grid)
    # print(f'Grid dimensions: {grid_width}x{grid_height}')
    total = 0
    for x in range(grid_width - 1):
        for y in range(grid_height - 1):
            point = aoc.utils.types.Point(x, y)
            if is_tree(grid, point):
                total += count_squares(grid, point)

    return total


def part2() -> int:
    # grid = aoc.utils.data.day_test_grid(3, 11)
    grid = aoc.utils.data.day_input_grid(3)
    forest = aoc.utils.forest.Forest(grid)
    total = 0
    for y in range(forest.height - 1):
        for x in range(forest.width - 1):
            if forest.is_not_tree(aoc.utils.types.Point(x, y)):
                continue
            # print(f'point1: {x}, {y}')
            for dy in range(forest.height - y):
                for dx in range(1, forest.width - x):
                    point2 = aoc.utils.types.Point(x + dx, y + dy)
                    if forest.is_not_tree(point2) or forest.outside(point2):
                        # print(f'point2 invalid: {point2.x}, {point2.y}')
                        continue
                    # print(f'point2: {point2.x}, {point2.y}')
                    point3 = aoc.utils.types.Point(point2.x - dy, point2.y + dx)
                    if forest.is_not_tree(point3) or forest.outside(point3):
                        continue
                    # print(f'point3: {point3.x}, {point3.y}')
                    point4 = aoc.utils.types.Point(point3.x - dx, point3.y - dy)
                    if forest.is_not_tree(point4) or forest.outside(point4):
                        continue
                    # print(f'point4: {point4.x}, {point4.y}')
                    total += 1
    return total


def main() -> None:
    lines = ['day03:']
    p1 = part1()
    lines.append(f'part 1: {p1}')
    p2 = part2()
    lines.append(f'part 2: {p2}')
    print('\n  '.join(lines))


if __name__ == '__main__':
    main()
