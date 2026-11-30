
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding=OpenAIEmbeddings(model='text-embedding-3-small',dimensions=32)

documents=[
    "paris is the captial of new york ",
    "hyderabad is captial of telangana",
    "Delhi is captial of India"
    ]

result=embedding.embed_documents(documents)

print(str(result))