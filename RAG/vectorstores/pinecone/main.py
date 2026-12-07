import os
from dotenv import load_dotenv
from pinecone import Pinecone

from langchain_pinecone import PineconeVectorStore

from embedding import embeddings
from document import players

load_dotenv()

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index=pc.Index("ipl-players")


vector_store=PineconeVectorStore(
    index=index,
    embedding=embeddings
)

ids=[
    "virat-kohli",
    "rohit-sharma",
    "ms-dhoni",
    "jasprit-bumrah",
    "rashid-khan"
]

stored_id=vector_store.add_documents(
    documents=players,
    ids=ids
)

"""print("Documents successfully stored!")
print("Stored IDs:", stored_id)

# Check index statistics
print(index.describe_index_stats())"""

query="who is an afghan leg-spin bowler?"
result=vector_store.similarity_search(
    query=query,
    k=2    
)
for doc in result:
    print(doc.page_content)
