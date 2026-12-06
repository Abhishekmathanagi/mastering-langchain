from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

folder = Path("/Users/abhiammu/Desktop/AI-ENGINEER/langchain/RAG/document_loaders/books")

docs = []

for pdf_file in folder.glob("*.pdf"):
    loader = PyPDFLoader(str(pdf_file))

    for doc in loader.lazy_load():
        doc.metadata["source"] = str(pdf_file)
        docs.append(doc)

print("Total pages:", len(docs))

for doc in docs:
    print(doc.metadata)