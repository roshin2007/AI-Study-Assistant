from langchain_community.document_loaders import PyPDFLoader
from langchain_community.llms import Ollama

# Load PDF
loader = PyPDFLoader("notes.pdf")
docs = loader.load()

# Get text from PDF
pdf_text = docs[0].page_content

# Load Ollama
llm = Ollama(model="llama3.2")

# Create prompt
prompt = f"""
Explain the following PDF content in simple words.

PDF Content:
{pdf_text}
"""

# Get answer
response = llm.invoke(prompt)

print(response)