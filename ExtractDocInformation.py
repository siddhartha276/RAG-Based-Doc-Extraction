from pypdf import PdfReader

file_path = r"C:\Users\santo\Documents\12210708_SiddharthaDhurve_NiCE_Offer.pdf"

reader = PdfReader(file_path)

text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"

print(text)