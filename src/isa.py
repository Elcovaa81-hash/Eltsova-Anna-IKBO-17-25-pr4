"""Описание системы команд УВМ."""

COMMAND_SIZE = 9
OPCODE_BITS = 5

OPCODES = {"load": 21, "read": 7, "write": 20, "bswap": 13}

FIELDS = {
    "load": (("B", 21), ("C", 28)),
    "read": (("B", 13), ("C", 21), ("D", 21)),
    "write": (("B", 21), ("C", 21)),
    "bswap": (("B", 21), ("C", 21)),
}

MNEMONICS = {code: name for name, code in OPCODES.items()}
