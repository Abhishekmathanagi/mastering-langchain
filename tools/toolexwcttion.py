
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from dotenv import load_dotenv
from langchain.messages import ToolMessage,HumanMessage

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b

@tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@tool
def divide(a: float, b: float) -> float:
    """Divide the first number by the second number."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# 3. Bind tools to LLM
tools = [multiply, add, divide]
llm_with_tools = llm.bind_tools(tools)
query=HumanMessage("can u multiply 3 with 7")
messages=[query]
result=llm_with_tools.invoke(messages)
messages.append(result)
print(messages)
tool_result=multiply.invoke(result.tool_calls[0])
messages.append(tool_result)

print(llm_with_tools.invoke(messages).content)