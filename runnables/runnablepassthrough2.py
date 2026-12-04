from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough
from dotenv import load_dotenv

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

joke_gen_chain=RunnableSequence(prompt1,model,parser)

parralel_chain=RunnableParallel({
    'joke':RunnablePassthrough(),
    'explaination':RunnableSequence(prompt2,model,parser)
})

final_chain=RunnableSequence(joke_gen_chain,parralel_chain)

print(final_chain.invoke({'topic':'AI'}))