from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

chat_template=ChatPromptTemplate([
    ('system','ur a helpful{domain} expert'),
    ('human','ecplain in simple words,what is {topic}')
])

prompt=chat_template.invoke({'domain':'cricket','topic':'virat'})

print(prompt)