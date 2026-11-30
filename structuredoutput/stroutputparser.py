from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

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

propmpt1=template1.invoke({'topic':'blackhole'})
result=model.invoke(propmpt1)
prompt2=template2.invoke({'text':result.content})
result2=model.invoke(prompt2)
print(result)
print(result2.content)