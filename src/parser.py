"""Разбор CSV-программы в промежуточное представление."""

import csv

from src.isa import FIELDS, OPCODES


def parse_row(row):
    """Преобразовать строку CSV в словарь полей команды."""
    name = row[0].lower()
    if name not in OPCODES:
        raise ValueError(f"неизвестная команда: {name}")
    fields = FIELDS[name]
    args = row[1:]
    if len(args) != len(fields):
        raise ValueError(f"{name}: ожидается аргументов: {len(fields)}")
    command = {"A": OPCODES[name]}
    for (field, bits), text in zip(fields, args):
        value = int(text, 0)
        if not 0 <= value < (1 << bits):
            raise ValueError(f"{name}: поле {field} вне диапазона")
        command[field] = value
    return command


def parse_program(lines):
    """Разобрать строки программы, пропуская пустые и комментарии."""
    program = []
    for number, row in enumerate(csv.reader(lines), start=1):
        row = [cell.strip() for cell in row]
        if not any(row) or row[0].startswith("#"):
            continue
        try:
            program.append(parse_row(row))
        except ValueError as error:
            raise ValueError(f"строка {number}: {error}") from error
    return program
