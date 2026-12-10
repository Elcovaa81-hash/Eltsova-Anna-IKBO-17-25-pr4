"""Интерпретатор УВМ."""

import argparse
import sys

from src.alu import bswap
from src.encoder import decode
from src.isa import COMMAND_SIZE, OPCODES
from src.memory import Memory


def execute_load(memory, command):
    """Загрузить константу."""
    memory.write(command["B"], command["C"])


def execute_read(memory, command):
    """Прочитать значение по адресу со смещением."""
    address = memory.read(command["C"]) + command["B"]
    memory.write(command["D"], memory.read(address))


def execute_write(memory, command):
    """Скопировать значение из ячейки B в ячейку C."""
    memory.write(command["C"], memory.read(command["B"]))


def execute_bswap(memory, command):
    """Выполнить bswap над ячейкой C, результат в ячейку B."""
    memory.write(command["B"], bswap(memory.read(command["C"])))


HANDLERS = {
    OPCODES["load"]: execute_load,
    OPCODES["read"]: execute_read,
    OPCODES["write"]: execute_write,
    OPCODES["bswap"]: execute_bswap,
}


def run(code, memory=None):
    """Загрузить программу с адреса 0 и выполнить ее."""
    if len(code) % COMMAND_SIZE:
        raise ValueError("длина программы не кратна размеру команды")
    memory = memory or Memory()
    for address, byte in enumerate(code):
        memory.write(address, byte)
    for counter in range(0, len(code), COMMAND_SIZE):
        data = bytes(memory.cells[counter:counter + COMMAND_SIZE])
        command = decode(data)
        if command["A"] not in HANDLERS:
            raise ValueError(f"команда не поддерживается: {command['A']}")
        HANDLERS[command["A"]](memory, command)
    return memory


def parse_range(text):
    """Разобрать диапазон вида 'начало-конец'."""
    start, end = (int(part, 0) for part in text.split("-"))
    if start > end:
        raise ValueError("начало диапазона больше конца")
    return start, end


def main(argv=None):
    """Точка входа интерпретатора."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")
    parser.add_argument("program", help="двоичный файл программы")
    parser.add_argument("dump", help="XML-файл дампа памяти")
    parser.add_argument("range", help="диапазон адресов, например 0-100")
    args = parser.parse_args(argv)
    try:
        start, end = parse_range(args.range)
        with open(args.program, "rb") as file:
            memory = run(file.read())
        memory.dump(args.dump, start, end)
    except (OSError, ValueError) as error:
        sys.exit(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
