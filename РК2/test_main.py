import unittest

from main import (
    Computer,
    Installation,
    OperatingSystem,
    minimum_disk_sizes,
    sorted_installations,
    systems_starting_with_a,
)


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.computers = [
            Computer(10, "Ноутбук"),
            Computer(20, "Рабочая станция"),
            Computer(30, "Резервный компьютер"),
        ]
        self.systems = [
            OperatingSystem(1, "Windows 11", 40, 10),
            OperatingSystem(2, "Альт", 18, 10),
            OperatingSystem(3, "Астра", 12, 20),
            OperatingSystem(4, "Arch Linux", 30, 20),
        ]

    def test_selects_systems_starting_with_cyrillic_a(self):
        self.assertEqual(
            systems_starting_with_a(self.systems, self.computers),
            [("Альт", "Ноутбук"), ("Астра", "Рабочая станция")],
        )

    def test_sorts_computers_by_minimum_disk_size(self):
        self.assertEqual(
            minimum_disk_sizes(self.systems, self.computers),
            [("Рабочая станция", 12), ("Ноутбук", 18)],
        )

    def test_joins_installations_and_sorts_by_system_name(self):
        installations = [
            Installation(3, 10),
            Installation(2, 20),
            Installation(1, 20),
            Installation(2, 10),
        ]
        self.assertEqual(
            sorted_installations(self.systems, self.computers, installations),
            [
                ("Windows 11", "Рабочая станция"),
                ("Альт", "Рабочая станция"),
                ("Альт", "Ноутбук"),
                ("Астра", "Ноутбук"),
            ],
        )


if __name__ == "__main__":
    unittest.main()
