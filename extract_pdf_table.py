import pdfplumber
import pandas as pd

pdf_path = "sample_raw_100rows.pdf"   # <-- pastikan PDF ada di folder yg sama

rows = []

with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        tables = page.extract_tables()
        for table in tables:
            df = pd.DataFrame(table[1:], columns=table[0])
            rows.append(df)

if rows:
    result = pd.concat(rows, ignore_index=True)
    result.to_excel("extracted.xlsx", index=False)
    print("Saved to extracted.xlsx")
else:
    print("No tables found")
