from langchain_community.document_loaders import CSVLoader

loader=CSVLoader(file_path='/Users/abhiammu/Desktop/AI-ENGINEER/langchain/RAG/document_loaders/student_records_100.csv')

data=loader.load()

print((data)[1])