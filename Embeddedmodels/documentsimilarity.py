from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding=OpenAIEmbeddings(model='text-embedding-3-small',dimensions=300)

sentences = [
    "Artificial intelligence enables machines to perform tasks that require human intelligence.",
    "Machine learning allows computers to learn patterns from data.",
    "Generative AI can generate text, images, and code.",
    "Embeddings convert text into numerical vectors that capture semantic meaning.",
    "Retrieval augmented generation helps language models answer questions using external knowledge."
]

query='tell me about genai'

doc_embeddings=embedding.embed_documents(sentences)
query_embedding=embedding.embed_query(query)

score=cosine_similarity([query_embedding],doc_embeddings)[0]

index,score=sorted(list(enumerate(score)),key=lambda x:x[1])[-1]

print(query)
print(sentences[index])
print("similarity score is :",score)
