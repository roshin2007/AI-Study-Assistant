import streamlit as st

from study_assistant import (
    load_pdf,
    search_wikipedia,
    search_duckduckgo,
    get_youtube_transcript,
    ask_ollama
)

st.set_page_config(page_title="AI Study Assistant")

st.title("📚 AI Study Assistant")

pdf_file = st.file_uploader("Upload PDF", type="pdf")

question = st.text_input("Ask your question")

video_id = st.text_input("YouTube Video ID (Optional)")

if st.button("Get Answer"):

    if pdf_file is None:
        st.warning("Please upload a PDF.")
        st.stop()

    if question.strip() == "":
        st.warning("Please enter a question.")
        st.stop()

    with open("uploaded_notes.pdf", "wb") as f:
        f.write(pdf_file.getbuffer())

    pdf_text = load_pdf("uploaded_notes.pdf")

    wiki_text = search_wikipedia(question)

    web_text = search_duckduckgo(question)

    if video_id.strip():
        youtube_text = get_youtube_transcript(video_id)
    else:
        youtube_text = "No YouTube video provided."

    answer = ask_ollama(
        question,
        pdf_text,
        wiki_text,
        web_text,
        youtube_text
    )

    st.subheader("📄 PDF")
    st.write(pdf_text[:1500])

    st.subheader("📖 Wikipedia")
    st.write(wiki_text)

    st.subheader("🌐 DuckDuckGo")
    st.write(web_text)

    st.subheader("▶️ YouTube Transcript")
    st.write(youtube_text[:1500])

    st.subheader("🤖 Final AI Answer")
    st.write(answer)