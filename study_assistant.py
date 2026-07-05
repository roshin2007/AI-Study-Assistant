from langchain_community.document_loaders import PyPDFLoader
from langchain_community.llms import Ollama
import wikipedia
from ddgs import DDGS
from youtube_transcript_api import YouTubeTranscriptApi

wikipedia.set_lang("en")


# ---------- PDF ----------

def load_pdf(pdf_file):
    loader = PyPDFLoader(pdf_file)
    docs = loader.load()

    text = ""
    for doc in docs:
        text += doc.page_content + "\n"

    return text


# ---------- Wikipedia ----------

def search_wikipedia(topic):
    try:
        results = wikipedia.search(topic)

        if len(results) == 0:
            return "No Wikipedia information found."

        return wikipedia.summary(results[0], sentences=3)

    except Exception as e:
        return f"Wikipedia Error: {e}"


# ---------- DuckDuckGo ----------

def search_duckduckgo(query):
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))

        if not results:
            return "No DuckDuckGo results found."

        text = ""

        for result in results:
            text += f"Title: {result['title']}\n"
            text += f"{result['body']}\n\n"

        return text

    except Exception as e:
        return f"DuckDuckGo Error: {e}"


# ---------- YouTube ----------

def get_youtube_transcript(video_id):
    try:
        transcript = YouTubeTranscriptApi().fetch(video_id)

        text = ""

        for line in transcript:
            text += line.text + " "

        return text

    except Exception as e:
        return f"YouTube Error: {e}"


# ---------- Ollama ----------

def ask_ollama(question, pdf_text, wiki_text, web_text, youtube_text):

    llm = Ollama(model="llama3.2")

    prompt = f"""
Answer the question using all available sources.

Question:
{question}

PDF:
{pdf_text}

Wikipedia:
{wiki_text}

DuckDuckGo:
{web_text}

YouTube:
{youtube_text}

Give one clear final answer.
"""

    return llm.invoke(prompt)