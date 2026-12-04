
from langchain_docling import DoclingLoader

loader=DoclingLoader(
    file_path="langchain/RAG/document_loaders/about_claude_multipage.pdf"
)

docs=loader.load()
"""print(docs)
print(type(docs[0]))
print(docs[0].page_content)
print(docs[0].metadata)"""
for i, doc in enumerate(docs):
    print(f"\nDocument {i + 1}")
    print("Content:", doc.page_content[:200])
    print("Metadata:", doc.metadata)