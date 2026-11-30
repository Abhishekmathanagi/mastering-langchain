from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
llm=HuggingFacePipeline.from_model_id(
    model_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
    task='text-generation',
    )


model=ChatHuggingFace(llm=llm)

template1=PromptTemplate(
    template='write a report on {topic}',
    input_variables=['topic']
)

template2=PromptTemplate(
    template='write a 5 lines summary onthe following text. /n{text}',
    input_variables=['text']
)

parser=StrOutputParser()

chain=template1 | model | parser | template2 | model | parser

result=chain.invoke({'topic':'black hole'})

print(result)