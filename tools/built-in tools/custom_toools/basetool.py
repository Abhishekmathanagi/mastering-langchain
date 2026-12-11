from langchain_core.tools import BaseTool
from typing import Type
from pydantic import BaseModel,Field

class MultiplyInput(BaseModel):
    a:int=Field(required=True,description="the first number to multiply")
    b:int=Field(required=True,description="the second number to multiply")
    
class MultiplyTool(BaseTool):
    name:str="multiply"
    description:str="multiply two numbers"
    
    args_schema:type[BaseModel]=MultiplyInput
    
    def _run(self,a:int,b:int)->int:
        return a * b
    
Multiplytool=MultiplyTool()
result=Multiplytool.invoke({'a':3,'b':5})
print(result)