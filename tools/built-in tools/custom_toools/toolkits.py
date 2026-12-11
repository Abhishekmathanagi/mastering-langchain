from langchain_core.tools import tool
#custom tools
@tool
def add(a:int,b:int)->int:
    """add two numbers"""
    return a+b

@tool
def mul(a:int,b:int)->int:
    """multiply two numbers"""
    return a*b

class MathToolkit:
    def get_tools(self):
        return [add,mul]
    
toolkit=MathToolkit()
tools=toolkit.get_tools()

for tool in tools:
    print(tool.name,"=>",tool.description)
    