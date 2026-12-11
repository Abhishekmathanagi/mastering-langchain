from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchResults
from dotenv import load_dotenv

load_dotenv()

llm=ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)
search_tool=DuckDuckGoSearchResults(
    output_format="list"
)

tools=[search_tool]
llm_with_tools=llm.bind_tools(tools)
response=llm_with_tools.invoke("what are the latest updates done in langchain??")

print(response.content)
print(response.tool_calls)

for tool_call in response.tool_calls:
    result = search_tool.invoke(tool_call["args"])
    print(result)
    
