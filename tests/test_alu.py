"""Тесты АЛУ."""

import unittest

from src.alu import bswap
from tests.helpers import run_example


class AluTest(unittest.TestCase):
    """Проверка команды bswap."""

    def test_function(self):
        """Байты переставляются в обратном порядке."""
        self.assertEqual(bswap(0x11223344), 0x44332211)

    def test_program(self):
        """Результат сохраняется в память."""
        memory = run_example("bswap.csv")
        expected = [0x00102030, 0x30201000, 0x00102030]
        self.assertEqual(memory.cells[1000:1003], expected)


if __name__ == "__main__":
    unittest.main()
