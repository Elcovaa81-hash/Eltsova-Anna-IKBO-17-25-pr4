"""Объединенная память команд и данных."""

import xml.etree.ElementTree as ET

MEMORY_SIZE = 1 << 21


class Memory:
    """Линейная память УВМ."""

    def __init__(self, size=MEMORY_SIZE):
        """Создать память, заполненную нулями."""
        self.cells = [0] * size

    def check(self, address):
        """Проверить, что адрес лежит в пределах памяти."""
        if not 0 <= address < len(self.cells):
            raise ValueError(f"адрес вне памяти: {address}")

    def read(self, address):
        """Прочитать ячейку."""
        self.check(address)
        return self.cells[address]

    def write(self, address, value):
        """Записать значение в ячейку."""
        self.check(address)
        self.cells[address] = value

    def dump(self, path, start, end):
        """Сохранить ячейки start..end (включительно) в XML."""
        self.check(start)
        self.check(end)
        root = ET.Element("memory")
        root.text = "\n  "
        for address in range(start, end + 1):
            cell = ET.SubElement(root, "cell", address=str(address))
            cell.text = str(self.cells[address])
            cell.tail = "\n  " if address < end else "\n"
        tree = ET.ElementTree(root)
        tree.write(path, encoding="utf-8", xml_declaration=True)
