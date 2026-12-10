"""CLI ассемблера УВМ."""

import argparse
import sys

from src.encoder import encode
from src.parser import parse_program


def build_arg_parser():
    """Создать разборщик аргументов командной строки."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ")
    parser.add_argument("source", help="исходный CSV-файл")
    parser.add_argument("output", help="двоичный файл-результат")
    parser.add_argument("--test", action="store_true", help="режим теста")
    return parser


def format_fields(command):
    """Представить команду в виде 'A=.., B=..'."""
    return ", ".join(f"{key}={value}" for key, value in command.items())


def format_bytes(data):
    """Представить байты в виде '0xB5, 0x56, ...'."""
    return ", ".join(f"0x{byte:02X}" for byte in data)


def main(argv=None):
    """Точка входа ассемблера."""
    args = build_arg_parser().parse_args(argv)
    try:
        with open(args.source, encoding="utf-8") as file:
            program = parse_program(file)
        code = [encode(command) for command in program]
        with open(args.output, "wb") as file:
            file.write(b"".join(code))
    except (OSError, ValueError) as error:
        sys.exit(f"Ошибка: {error}")
    print(f"Ассемблировано команд: {len(program)}")
    if args.test:
        for command, data in zip(program, code):
            print(format_fields(command))
            print(format_bytes(data))


if __name__ == "__main__":
    main()
