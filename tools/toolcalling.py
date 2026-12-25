
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

# 1. Initialize LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# 2. Create custom tools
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

# 4. Invoke LLM
response = llm_with_tools.invoke(
    "Multiply 25 by 8 and then add 100 to the result."
)

# 5. Inspect tool calls
print("Tool Calls:", response.tool_calls)
