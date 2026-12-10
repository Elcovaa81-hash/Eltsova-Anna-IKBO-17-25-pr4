"""Проверка полей по тестам спецификации."""

import unittest

from src.parser import parse_program

SOURCE = ["load,693,126", "read,51,427,118", "write,145,675",
          "bswap,974,655"]
EXPECTED = [
    {"A": 21, "B": 693, "C": 126},
    {"A": 7, "B": 51, "C": 427, "D": 118},
    {"A": 20, "B": 145, "C": 675},
    {"A": 13, "B": 974, "C": 655},
]


class ParserTest(unittest.TestCase):
    """Тесты разбора программы."""

    def test_spec_fields(self):
        """Поля совпадают со спецификацией."""
        self.assertEqual(parse_program(SOURCE), EXPECTED)

    def test_errors(self):
        """Неверные команды отклоняются."""
        for line in ["jump,1", "load,1", "read,9000,1,1"]:
            with self.assertRaises(ValueError):
                parse_program([line])


if __name__ == "__main__":
    unittest.main()
