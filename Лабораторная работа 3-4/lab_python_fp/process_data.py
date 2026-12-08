import json
import re
from argparse import ArgumentParser
from pathlib import Path

if __package__:
    from .cm_timer import cm_timer_1
    from .field import field
    from .gen_random import gen_random
    from .print_result import print_result
    from .unique import Unique
else:
    from cm_timer import cm_timer_1
    from field import field
    from gen_random import gen_random
    from print_result import print_result
    from unique import Unique


@print_result
def f1(data):
    return sorted(Unique(field(data, "job-name"), ignore_case=True), key=str.casefold)


@print_result
def f2(names):
    return list(filter(re.compile(r"программист\b", re.IGNORECASE).match, names))


@print_result
def f3(names):
    return list(map(lambda name: f"{name} с опытом Python", names))


@print_result
def f4(names):
    salaries = gen_random(len(names), 100_000, 200_000)
    return [f"{name}, зарплата {pay} руб." for name, pay in zip(names, salaries)]


if __name__ == "__main__":
    parser = ArgumentParser(description="Обработка списка вакансий")
    default_path = Path(__file__).resolve().parent.parent / "data_light.json"
    parser.add_argument("path", nargs="?", type=Path, default=default_path)
    path = parser.parse_args().path
    with path.open(encoding="utf-8-sig") as file:
        data = json.load(file)

    with cm_timer_1():
        f4(f3(f2(f1(data))))
