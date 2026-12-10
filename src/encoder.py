"""Кодирование и декодирование машинных команд."""

from src.isa import COMMAND_SIZE, FIELDS, MNEMONICS, OPCODE_BITS


def encode(command):
    """Упаковать команду в 9 байт (little-endian)."""
    value = command["A"]
    shift = OPCODE_BITS
    for field, bits in FIELDS[MNEMONICS[command["A"]]]:
        value |= command[field] << shift
        shift += bits
    return value.to_bytes(COMMAND_SIZE, "little")


def decode(data):
    """Распаковать 9 байт в промежуточное представление."""
    value = int.from_bytes(data, "little")
    opcode = value & ((1 << OPCODE_BITS) - 1)
    if opcode not in MNEMONICS:
        raise ValueError(f"неизвестный код операции: {opcode}")
    command = {"A": opcode}
    shift = OPCODE_BITS
    for field, bits in FIELDS[MNEMONICS[opcode]]:
        command[field] = (value >> shift) & ((1 << bits) - 1)
        shift += bits
    return command
