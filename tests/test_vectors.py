"""Тесты задачи: bswap над вектором длины 7."""

import unittest

from src.alu import bswap
from tests.helpers import run_example

LENGTH = 7
CASES = {
    "vector_small.csv": (1000, 2000),
    "vector_hex.csv": (1100, 2100),
    "vector_mixed.csv": (1200, 2200),
}


class VectorTest(unittest.TestCase):
    """Проверка трех примеров."""

    def test_vectors(self):
        """Новый вектор содержит bswap каждого элемента."""
        for name, (source, target) in CASES.items():
            cells = run_example(name).cells
            values = cells[source:source + LENGTH]
            expected = [bswap(value) for value in values]
            self.assertEqual(cells[target:target + LENGTH], expected)


if __name__ == "__main__":
    unittest.main()
