from exporters import *

rows = [
    {"name": "Ramen", "price": 1.5, "amount": 290},
    {"name": "T-Shirt", "price": 130, "amount": 9},
]

csv_exporter = CsvExporter()
print("===CsvExporter===")
print(csv_exporter.export(rows))
print()

markdown_exporter = MarkdownExporter()
print("===MarkdownExporter===")
print(markdown_exporter.export(rows))

empty_rows = []
try:
    csv_exporter.export(empty_rows)
except ValueError as e:
    print(e)

try:
    markdown_exporter.export(empty_rows)
except ValueError as e:
    print(e)