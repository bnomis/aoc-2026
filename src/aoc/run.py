#!/usr/bin/env python
import datetime
import importlib

import aoc.utils.paths


def run_day(day: int) -> None:
    module_name = 'aoc.days.day%02d.run' % day
    mod = importlib.import_module(module_name)
    mod.main()


def main() -> None:
    print('Advent of code 2026')
    today = datetime.date.today()
    xmas = datetime.date(2026, 12, 25)
    end = 25
    if today < xmas:
        end = today.day

    for day in range(1, end + 1):
        day_dir = aoc.utils.paths.day_dir(day)
        if day_dir.exists():
            run_day(day)


if __name__ == '__main__':
    main()
