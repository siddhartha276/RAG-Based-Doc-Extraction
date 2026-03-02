from pypdf import PdfReader

file_path = r"C:\Users\User\Downloads\final.pdf"

reader = PdfReader(file_path)

text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"

print(text)