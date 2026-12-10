"""CLI ассемблера УВМ."""

import argparse
import sys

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


def main(argv=None):
    """Точка входа ассемблера."""
    args = build_arg_parser().parse_args(argv)
    try:
        with open(args.source, encoding="utf-8") as file:
            program = parse_program(file)
    except (OSError, ValueError) as error:
        sys.exit(f"Ошибка: {error}")
    if args.test:
        for command in program:
            print(format_fields(command))


if __name__ == "__main__":
    main()
