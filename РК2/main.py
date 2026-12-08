from dataclasses import dataclass
from operator import itemgetter


@dataclass
class OperatingSystem:
    id: int
    name: str
    disk_gb: int
    computer_id: int


@dataclass
class Computer:
    id: int
    name: str


@dataclass
class Installation:
    os_id: int
    computer_id: int


def systems_starting_with_a(systems, computers):
    computer_names = {pc.id: pc.name for pc in computers}
    return [
        (os.name, computer_names[os.computer_id])
        for os in systems
        if os.name.startswith("А")
    ]


def minimum_disk_sizes(systems, computers):
    minimums = []
    for pc in computers:
        sizes = [os.disk_gb for os in systems if os.computer_id == pc.id]
        if sizes:
            minimums.append((pc.name, min(sizes)))
    return sorted(minimums, key=itemgetter(1))


def sorted_installations(systems, computers, installations):
    computer_names = {pc.id: pc.name for pc in computers}
    system_names = {os.id: os.name for os in systems}
    pairs = [
        (system_names[link.os_id], computer_names[link.computer_id])
        for link in installations
    ]
    return sorted(pairs, key=itemgetter(0))


def main():
    computers = [
        Computer(1, "Ноутбук"),
        Computer(2, "Рабочая станция"),
        Computer(3, "Домашний ПК"),
    ]
    systems = [
        OperatingSystem(1, "Windows 11", 40, 1),
        OperatingSystem(2, "Альт Рабочая станция", 18, 1),
        OperatingSystem(3, "Астра Линукс", 12, 2),
        OperatingSystem(4, "Ubuntu 24.04", 24, 3),
    ]
    installations = [
        Installation(1, 1), Installation(1, 3), Installation(2, 1),
        Installation(3, 2), Installation(4, 3),
    ]

    print("В1. ОС на букву «А» и их компьютеры")
    for os_name, computer_name in systems_starting_with_a(systems, computers):
        print(os_name, computer_name, sep=" — ")

    print("\nВ2. Минимальный размер ОС на каждом компьютере")
    for name, size in minimum_disk_sizes(systems, computers):
        print(f"{name} — {size} ГБ")

    print("\nВ3. Установки, отсортированные по названию ОС")
    for os_name, computer_name in sorted_installations(
        systems, computers, installations
    ):
        print(os_name, computer_name, sep=" — ")


if __name__ == "__main__":
    main()
