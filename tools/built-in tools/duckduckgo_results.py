from langchain_community.tools import DuckDuckGoSearchResults

search_tool=DuckDuckGoSearchResults(
    output_format="list",
    num_results=2
)
print(search_tool.name)
query="what about duckduckgosearchresult??"
result=search_tool.invoke(query)
print(result)
print(search_tool.description)
print(search_tool.args)