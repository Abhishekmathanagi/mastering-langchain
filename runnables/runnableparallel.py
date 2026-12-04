from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel

load_dotenv()
model=ChatOpenAI(model='gpt-4o-mini')

prompt1=PromptTemplate(
    template="generate a tweet about {topic}",
    input_variables=['topic']
)

prompt2=PromptTemplate(
    template="generate a linkdin post about{topic}",
    input_variables=['topic']
)

parser=StrOutputParser()

parallel_chain=RunnableParallel({
    'tweet':RunnableSequence(prompt1,model,parser),
    'linkdin':RunnableSequence(prompt2,model,parser)
})

result=parallel_chain.invoke({'topic':"AI"})

print(result)