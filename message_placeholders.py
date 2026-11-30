
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

Mplaceholder = ChatPromptTemplate([
    ('system', 'You are a company customer service assistant.'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human', '{query}')
])

chat_history = []

with open('chat_history.txt', 'r') as f:
    chat_history.extend(f.readlines())

print(chat_history)

prompt = Mplaceholder.invoke({
    'chat_history': chat_history,
    'query': 'Where is my refund?'
})

print(prompt)
