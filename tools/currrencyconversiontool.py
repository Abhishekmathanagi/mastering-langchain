
import requests
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.tools import InjectedToolArg
from typing import Annotated
import json

load_dotenv()

# Tool 1: Get conversion rate
@tool
def get_coverversion_factor(base_currency: str, target_currency: str) -> dict:
    """
    Fetch the currency conversion factor between two currencies.
    """

    url = f"https://v6.exchangerate-api.com/v6/d7ef01aa1115e4809c900cc0/pair/{base_currency}/{target_currency}"

    response = requests.get(url)
    return response.json()


# Tool 2: Convert currency
@tool
def convert(
    base_currency_value: int,
    conversion_rate: Annotated[float, InjectedToolArg]
) -> float:
    """
    Calculate target currency value using the conversion rate.
    """

    return base_currency_value * conversion_rate


# Tool binding
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

llm_with_tools = llm.bind_tools(
    [get_coverversion_factor, convert]
)

# Initial message
messages = [
    HumanMessage(
        content="What is the conversion factor between USD and INR, "
                "and based on that convert 10 USD to INR?"
    )
]

# First LLM call
ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)

conversion_rate = None

# Execute tool calls
for tool_call in ai_message.tool_calls:

    if tool_call["name"] == "get_coverversion_factor":

        # Execute first tool
        tool_message1 = get_coverversion_factor.invoke(
            tool_call["args"]
        )

        # Extract conversion rate
        conversion_rate = tool_message1["conversion_rate"]

        # Append tool response
        from langchain_core.messages import ToolMessage

        messages.append(
            ToolMessage(
                content=json.dumps(tool_message1),
                tool_call_id=tool_call["id"]
            )
        )

    elif tool_call["name"] == "convert":

        # Inject conversion rate manually
        args = tool_call["args"]
        args["conversion_rate"] = conversion_rate

        # Execute second tool
        result = convert.invoke(args)

        messages.append(
            ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"]
            )
        )

# Get final response
final_response = llm_with_tools.invoke(messages)

print(final_response.content)
