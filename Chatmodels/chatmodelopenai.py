from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='gpt-4o-mini',temperature=0,max_completion_tokens=10)

result=model.invoke("write a poem on genai for ai enginner perceptive  in 2 lines")

print(result.content)