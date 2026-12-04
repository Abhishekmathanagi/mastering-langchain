from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough,RunnableLambda

from dotenv import load_dotenv

load_dotenv()

prompt=PromptTemplate(
    template="write a joke about {topic}",
    input_variables=['topic']
)

def word_count(text):
    return len(text.split())


model=ChatOpenAI(model='gpt-4o-mini')

parser=StrOutputParser()

joke_gen=RunnableSequence(prompt,model,parser)

parallel=RunnableParallel({
    'joke':RunnablePassthrough(),
    'word_count':RunnableLambda(word_count)
    
})
final_Chian=RunnableSequence(joke_gen,parallel)
result=final_Chian.invoke({'topic':'world'})
final_result="""{}\n word count-{}""".format(result['joke'],result['word_count'])
print(final_result)