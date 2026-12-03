import aoc.utils.types


class Forest:
    def __init__(self, grid: list[list[str]]):
        self.grid = grid
        self.width = len(grid[0])
        self.height = len(grid)
        self.trees = set()
        self.trees = self.find_trees()

    def find_trees(self) -> set[tuple]:
        trees = set()
        for x in range(self.width):
            for y in range(self.height):
                if self.grid[y][x] == '#':
                    trees.add((x, y))
        return trees

    def char_at_point(self, point: aoc.utils.types.Point) -> str:
        return self.grid[point.y][point.x]

    def inside(self, point: aoc.utils.types.Point) -> bool:
        return point.x >= 0 and point.x < self.width and point.y >= 0 and point.y < self.height

    def outside(self, point: aoc.utils.types.Point) -> bool:
        return not self.inside(point)

    def is_tree(self, point: aoc.utils.types.Point) -> bool:
        return point in self.trees

    def is_not_tree(self, point: aoc.utils.types.Point) -> bool:
        return not self.is_tree(point)
