from langchain_community.llms import Ollama

llm = Ollama(model="llama3.2")

response = llm.invoke("What is Artificial Intelligence?")

print(response)