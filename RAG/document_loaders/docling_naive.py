from docling.document_converter import DocumentConverter

converter=DocumentConverter()

result=converter.convert("/Users/abhiammu/Desktop/AI-ENGINEER/langchain/RAG/document_loaders/student_details.pdf")

doc=result.document
markdown=doc.export_to_markdown()

for table in doc.tables:
    print(table.export_to_dataframe())