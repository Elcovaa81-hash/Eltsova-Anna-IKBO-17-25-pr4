"""Проверка байтов по тестам спецификации."""

import unittest

from src.encoder import decode, encode
from src.parser import parse_program

CASES = {
    "load,693,126": "B5 56 00 F8 01 00 00 00 00",
    "read,51,427,118": "67 06 AC 06 00 3B 00 00 00",
    "write,145,675": "34 12 00 8C 0A 00 00 00 00",
    "bswap,974,655": "CD 79 00 3C 0A 00 00 00 00",
}


class EncoderTest(unittest.TestCase):
    """Тесты машинного кода."""

    def test_spec_bytes(self):
        """Кодирование и декодирование совпадают со спецификацией."""
        for line, expected in CASES.items():
            command = parse_program([line])[0]
            data = bytes.fromhex(expected)
            self.assertEqual(encode(command), data)
            self.assertEqual(decode(data), command)


if __name__ == "__main__":
    unittest.main()
