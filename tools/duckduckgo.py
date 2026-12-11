from langchain_community.tools import DuckDuckGoSearchRun

search_tool=DuckDuckGoSearchRun()

query="what is most used tool in langhchain"
result=search_tool.invoke(query)
print("tool name:",search_tool.name)
print(result)
print("description:",search_tool.description)
print("args:",search_tool.args)