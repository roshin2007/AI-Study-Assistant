from langchain_community.document_loaders import PyPDFLoader
from langchain_community.llms import Ollama
loader = PyPDFLoader("notes.pdf")
docs = loader.load()
pdf_text = docs[0].page_content
llm = Ollama(model="llama3.2")
question = input("ask a question")
prompt= f"""
Answer the following question based on the PDF content.
PDF Content:
{pdf_text}
question:
{question}
"""
response = llm.invoke(prompt)
print("\nAnswer:")
print(response)