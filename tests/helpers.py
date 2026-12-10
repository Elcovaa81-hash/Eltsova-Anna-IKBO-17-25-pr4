"""Общие функции тестов."""

from pathlib import Path

from src.encoder import encode
from src.interpreter import run
from src.parser import parse_program

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


def run_example(name):
    """Ассемблировать и выполнить пример, вернуть память."""
    text = (EXAMPLES / name).read_text(encoding="utf-8")
    program = parse_program(text.splitlines())
    return run(b"".join(encode(command) for command in program))
