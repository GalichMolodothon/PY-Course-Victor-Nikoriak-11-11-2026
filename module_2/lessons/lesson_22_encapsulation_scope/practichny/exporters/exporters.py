from abc import ABC, abstractmethod

__all__ = ["CsvExporter", "MarkdownExporter"]

def _join(cells, sep: str) -> str:
    return sep.join(str(cell) for cell in cells)

class Exporter(ABC):

    def export(self, rows: list[dict]) -> str:
        if not rows:
            raise ValueError(f"No row provided in {self.__class__.__name__} class")
        columns = list(rows[0].keys())
        lines = [self._header(columns)]
        for row in rows:
            values = [row.get(col) for col in columns]
            lines.append(self._row(values))

        return "\n".join(lines)

    @abstractmethod
    def _header(self, columns: list) -> str:
        ...

    @abstractmethod
    def _row(self, values: list) -> str:
        ...

class CsvExporter(Exporter):
    def _header(self, columns: list) -> str:
        return _join(columns, ',')

    def _row(self, values: list) -> str:
        return _join(values, ',')

class MarkdownExporter(Exporter):
    def _header(self, columns: list) -> str:
        header = [f"{col:<8}" for col in columns]
        header_str = f"|{_join(header, '|')}|"

        return header_str + "\n" + "|" + "|".join("-" * 8 for _ in columns) + "|"

    def _row(self, values: list) -> str:
        line = [f"{col:<8}" for col in values]

        return f"|{_join(line, '|')}|"


if __name__ == "__main__":
    rows = [
        {"name": "Ramen", "price": 1.5, "amount": 290},
        {"name": "T-Shirt", "price": 130, "amount": 9},
    ]

    # csv_exporter = CsvExporter()
    # print(csv_exporter.export(rows))

    markdown_exporter = MarkdownExporter()
    print(markdown_exporter.export(rows))