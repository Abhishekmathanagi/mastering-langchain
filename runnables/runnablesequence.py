from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

from langchain_core.runnables import RunnableSequence

load_dotenv()

Prompt1=PromptTemplate(
    template="write a joke about {topic}",
    input_variables=['topic']
)

model=ChatOpenAI(model="gpt-4o-mini")

parser=StrOutputParser()
prompt2=PromptTemplate(
    template="explain the following joke-{text}",
    input_variables=['text']
)

chain=RunnableSequence(Prompt1,model,parser,prompt2,model)

print(chain.invoke({'topic':'langchain'}).content)

