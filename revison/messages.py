from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage,AIMessage,HumanMessage
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-4o-mini")

messages=[
    SystemMessage(content="your a best langchain developer"),
    HumanMessage(content="give me types of messages in langchain")
    
]

result=model.invoke(messages)
messages.append(AIMessage(content=result.content))
print(result)