from pypdf import PdfReader
import os
# print(os.getcwd())
from pathlib import Path

# resolve PDF path relative to the project (pdfllm/data/sample.pdf)
base = Path(__file__).resolve().parents[1]
pdf_path = base / 'data' / 'oops.pdf'
files = os.listdir(base / 'data')
print(f"Files in data directory: {files}")
# print(f"Looking for PDF at: {pdf_path}")
# if not pdf_path.exists():
# 	raise SystemExit(f"sample.pdf not found at {pdf_path}")

# reader = PdfReader(str(pdf_path))

doc =[]
text=""
for file in files:
	if file.endswith('.pdf'):
		pdf_path = base / 'data' / file
		reader = PdfReader(str(pdf_path))
		# text = ""
		for page in reader.pages:
			extracted = page.extract_text()
			if extracted:
				text += extracted
		doc.append(text)

# print("Number of pages:", len(reader.pages))
# text = ""
# for page in reader.pages:
# 	extracted = page.extract_text()
# 	if extracted:
# 		text += extracted

# print("Extracted text from PDF:")
# print(text)

# chunks = text.split("\n\n")

# print(f"Number of chunks: {len(chunks)}")
import re
# split on one-or-more blank lines (handles '\n', '\r\n' and whitespace)
# chunks = [p.strip() for p in re.split(r'\r?\n\s*\r?\n', text) if p.strip()]
# print(f"Number of chunks: {len(chunks)}")
# # print(chunks[0])
# print(chunks[0][:1000])  # print first 1000 characters of the first chunk   

def chunks_text(text, chunk_size=500, overlap=100):
	chunks_list=[]
	start =0
	while start <len(text):
		end = start+chunk_size
		chunks_list.append(text[start:end])
		start += chunk_size - overlap
	return chunks_list

chunks = chunks_text(text)