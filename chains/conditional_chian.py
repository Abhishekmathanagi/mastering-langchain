from langchain_openai import ChatOpenAI
from langchain_huggingface import ChatHuggingFace
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableBranch,RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field
from typing import Literal
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='gpt-4o-mini')

parser=StrOutputParser()

class Feedback(BaseModel):
    sentiment:Literal['postivie','negative']=Field(description='give the sentiment of the feedback')

parser2=PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template="Classify the sentiment of the following feedback into 'positive' or 'negative':\n{feedback}\n{format_instruction}",
    input_variables=['feedback'],
    partial_variables={'format_instruction':parser2.get_format_instructions()}
)


classifier_chain=prompt1 | model | parser

prompt2=PromptTemplate(
    template='write an apporiate response to this positive feedback\n{feedback}',
    input_variables=['feedback']
    )
prompt3=PromptTemplate(
    template='write an apporiate response to this negative feedback\n{feedback}',
    input_variables=['feedback']
    )

class Feedback(BaseModel):
    sentiment: Literal['positive', 'negative'] = Field(
        description='Give the sentiment of the feedback'
    )

parser2 = PydanticOutputParser(pydantic_object=Feedback)

classifier_chain = prompt1 | model | parser2

branch_chain = RunnableBranch(
    (lambda x: x.sentiment == 'positive', prompt2 | model | parser),
    (lambda x: x.sentiment == 'negative', prompt3 | model | parser),
    RunnableLambda(lambda x: "Could not find sentiment")
)
offer = """I purchased this air conditioner two months ago, and I am extremely happy with its performance. The cooling is excellent, and the room gets cold within just a few minutes. It operates quietly, even at night, and the energy consumption is reasonable. The installation process was smooth, and the customer support team was very helpful. Overall, it is an excellent product that offers great value for money. I would definitely recommend this air conditioner to others."""
final_chain=classifier_chain| branch_chain
result=final_chain.invoke({'feedback':offer})
#print(result)

final_chain.get_graph().print_ascii()