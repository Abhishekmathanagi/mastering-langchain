from langchain_core.runnables import RunnableLambda

def word_count(text):
    return len(text.split())

runnable_word_count=RunnableLambda(word_count)

print(runnable_word_count.invoke('hi this is abhishek mathangi '))