from langchain_docling import DoclingLoader
from pathlib import Path

file_path=Path(__file__).parent/"student_details.pdf"
loader=DoclingLoader(file_path=str(file_path))
docs=loader.load()

print(docs[0].page_content)