from openpyxl import load_workbook

file_path = r"C:\Users\User\Downloads\sample.xlsx"

workbook = load_workbook(file_path, data_only=True)

text = ""
for sheet in workbook.worksheets:
    text += f"\n--- Sheet: {sheet.title} ---\n"
    for row in sheet.iter_rows(values_only=True):
        row_values = [str(cell) for cell in row if cell is not None]
        if row_values:
            text += " | ".join(row_values) + "\n"

print(text)
