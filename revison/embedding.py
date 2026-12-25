from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()
model=OpenAIEmbeddings(model="text-embedding-3-small",dimensions=256)

result=model.embed_documents("""Artificial Intelligence is transforming the modern world by enabling machines to perform tasks that traditionally require human intelligence. It helps computers understand language, recognize patterns, solve problems, and make decisions. AI is widely used in healthcare, education, finance, transportation, and software development, improving productivity, accuracy, and efficiency.
             """)

print(result)
print(len(result))