"""Арифметико-логическое устройство."""

WORD_BYTES = 4


def bswap(value):
    """Изменить порядок байтов 32-битного слова."""
    data = (value & 0xFFFFFFFF).to_bytes(WORD_BYTES, "little")
    return int.from_bytes(data, "big")
