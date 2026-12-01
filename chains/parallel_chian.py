from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_huggingface import HuggingFaceEndpoint,HuggingFacePipeline,ChatHuggingFace
from langchain_core.runnables import RunnableParallel
from dotenv import load_dotenv

load_dotenv() 

model1=ChatOpenAI(model='gpt-4o-mini')
from langchain_huggingface import HuggingFacePipeline


llm = HuggingFacePipeline.from_model_id(
    model_id="gpt2",
    task="text-generation",
    pipeline_kwargs={
        "max_new_tokens": 100,
        "temperature": 0.7
    }
)
model2=llm

prompt1=PromptTemplate(
    template='Generate short and simple note from the following text\n{text}',
    input_variables=['text']
)

prompt2=PromptTemplate(
    template='generete 5 short question answers from the following text\n{text}',
    input_variables=['text']
)

prompt3=PromptTemplate(
    template='merge the provided notes and quiz into a single document \n {notes} and {quiz}',
    input_variables=['notes','quiz']
)

parser=StrOutputParser()

parallel_chain=({
    'notes':prompt1 | model1 |parser,
    'quiz':prompt2 | model2 |parser
})


merge_chain=prompt3 |model1|parser

chain=parallel_chain | merge_chain

text="""Artificial Intelligence is revolutionizing the healthcare industry by improving the way doctors diagnose and treat diseases. AI-powered systems can analyze medical images, identify potential health risks, and assist healthcare professionals in making accurate decisions. Machine learning algorithms can process large amounts of patient data and detect patterns that may not be easily visible to humans. AI chatbots also help patients receive basic medical information and schedule appointments. Additionally, AI-powered robots assist surgeons during complex operations, improving precision and efficiency. Despite these advantages, challenges such as data privacy, high implementation costs, and algorithmic bias remain important concerns. With continuous development, artificial intelligence has the potential to make healthcare more accessible, affordable, and effective."""
result=chain.invoke({
    'text':text})
#print(result)

chain.get_graph().print_ascii()