from langchain_text_splitters import CharacterTextSplitter
from langchain_docling import DoclingLoader

loader=DoclingLoader(
    file_path="/Users/abhiammu/Desktop/AI-ENGINEER/langchain/RAG/textsplliters/MACHINE LEARNING.pdf"
)
docs=loader.load()

splitter=CharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=0,
    separator=''
)

result=splitter.split_documents(docs)

print(result[2].page_content)