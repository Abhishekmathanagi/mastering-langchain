from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model="gpt-4o-mini",temperature=0.3,max_completion_tokens=None)

result=model.invoke("can you describe about the langchain")
print(result.content)