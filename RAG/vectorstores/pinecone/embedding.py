from langchain_huggingface import HuggingFaceEmbeddings
embeddings=HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
vector=embeddings.embed_query("who is viral kohli?")
print(len(vector))
print(vector[:5])