from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough

load_dotenv()

passthrough=RunnablePassthrough()

print(passthrough.invoke({'name':'abhishek'}))
#just paass the input without changing anything