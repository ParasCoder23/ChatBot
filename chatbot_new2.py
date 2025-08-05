# import streamlit as st
# from PyPDF2 import PdfReader
# import pandas as pd
# import speech_recognition as sr
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_community.embeddings import OpenAIEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain.chains.question_answering import load_qa_chain
# from langchain_community.chat_models import ChatOpenAI

# # 🔐 OpenAI API Key
# OPENAI_API_KEY = ""

# # 🎨 Custom CSS for UI
# st.markdown("""
# <style>
#     .stApp {
#         background: linear-gradient(to right, #fdfbfb, #ebedee);
#         font-family: 'Segoe UI', sans-serif;
#         color: #2c3e50;
#     }
#     h1, h2, h3 {
#         color: #2c3e50;
#         text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
#     }
#     .stTextInput > div > input {
#         border-radius: 10px;
#         border: 1px solid #9c27b0;
#         background-color: #ffffff;
#         color: #2c3e50;
#         padding: 0.5em;
#     }
#     .stButton > button {
#         background-color: #8e24aa;
#         color: white;
#         border-radius: 10px;
#         transition: 0.3s ease;
#         font-weight: bold;
#         padding: 0.4em 1em;
#         box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
#     }
#     .stButton > button:hover {
#         background-color: #6a1b9a;
#         transform: scale(1.05);
#     }
#     .stMarkdown {
#         background-color: #f3e5f5;
#         padding: 0.5em;
#         border-radius: 8px;
#         box-shadow: 1px 1px 3px rgba(0,0,0,0.05);
#     }
# </style>
# """, unsafe_allow_html=True)

# # 🧾 Sidebar for file upload
# st.sidebar.title("📁 Upload Your Files")
# uploaded_files = st.sidebar.file_uploader("Upload PDFs or Excel files", type=["pdf", "xlsx"], accept_multiple_files=True)

# # 🎙️ Voice Assistant
# if st.sidebar.button("🎤 Use Voice Assistant"):
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         st.write("Listening...")
#         audio = r.listen(source)
#         try:
#             voice_input = r.recognize_google(audio)
#             st.text_input("Your voice question:", value=voice_input)
#         except sr.UnknownValueError:
#             st.warning("Could not understand audio.")

# # 🧠 Initialize chat history
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# # 📄 Extract text from files
# texts = []
# for file in uploaded_files:
#     if file.name.endswith(".pdf"):
#         reader = PdfReader(file)
#         for page in reader.pages:
#             texts.append(page.extract_text())
#     elif file.name.endswith(".xlsx"):
#         df = pd.read_excel(file)
#         texts.append(df.to_string())

# # 🧠 Summarize Button
# if st.sidebar.button("🧾 Summarize Documents"):
#     st.subheader("📌 Summary")
#     st.write(" ".join(texts[:3]))  # Basic summary (first few chunks)

# # 🧩 Chunking
# text_splitter = RecursiveCharacterTextSplitter(
#     separators=["\n"],
#     chunk_size=1000,
#     chunk_overlap=150,
#     length_function=len
# )
# chunks = text_splitter.split_text("\n".join(texts))

# # 🔍 Embeddings and Vector Store
# embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
# vector_store = FAISS.from_texts(chunks, embeddings)

# # 💬 Display Chat History
# st.subheader("🕘 Chat History")
# for role, message in st.session_state.chat_history:
#     if role == "user":
#         st.markdown(f"**🧑 You:** {message}")
#     else:
#         st.markdown(f"**🤖 Bot:** {message}")

# # 💬 Chat Interface
# st.header("🤖 Ask Me Anything")
# user_question = st.text_input("Type your question here")

# if user_question:
#     # 🔎 Similarity Search
#     match = vector_store.similarity_search(user_question, k=5)

#     # 🧠 LLM with ReAct-style prompt
#     system_prompt = (
#         "You are a helpful assistant. First, reason step-by-step to understand the user's question. "
#         "Then act by answering clearly. If the question is unrelated to the documents, use general knowledge."
#     )

#     llm = ChatOpenAI(
#         openai_api_key=OPENAI_API_KEY,
#         temperature=0.3,
#         max_tokens=1000,
#         model_name="gpt-3.5-turbo",
#         system_message=system_prompt
#     )

#     # 🧠 QA Chain
#     chain = load_qa_chain(llm, chain_type="stuff")
#     response = chain.run(input_documents=match, question=user_question)

#     # ✅ Response Evaluation
#     if "I don't know" in response or len(response.strip()) < 10:
#         st.warning("🤔 I couldn't find a confident answer. Try rephrasing or uploading more relevant files.")
#     else:
#         st.success("✅ Answer:")
#         st.write(response)

#     # 💾 Save to chat history
#     st.session_state.chat_history.append(("user", user_question))
#     st.session_state.chat_history.append(("bot", response))

# # 🧹 Clear history
# if st.sidebar.button("🧹 Clear Chat History"):
#     st.session_state.chat_history = []


# -------------------------------------------------------------------------------------------------------------

import streamlit as st
import pandas as pd
import PyPDF2
import openai
from datetime import datetime

from config import OPENAI_API_KEY

# Set your OpenAI API key
openai.api_key = OPENAI_API_KEY

st.set_page_config(page_title="Smart Assistant - Paras Budhiraja", layout="wide")
st.title("🤖 Smart Assistant Dashboard 🤖")

# --- Sidebar: File Upload ---
st.sidebar.header("📂 Upload Files")
uploaded_files = st.sidebar.file_uploader(
    "Upload PDF or Excel files",
    type=["pdf", "xlsx", "xls"],
    accept_multiple_files=True
)

# --- Sidebar: Upload Status ---
if uploaded_files:
    st.sidebar.success(f"✅ {len(uploaded_files)} file(s) uploaded.")
else:
    st.sidebar.warning("⚠️ No files uploaded yet.")

# --- Main: File Summary ---
if uploaded_files:
    st.subheader("📦 Uploaded File Summary")
    for file in uploaded_files:
        file_type = file.name.split('.')[-1].lower()
        st.markdown(f"**📄 {file.name}** — *{file_type.upper()}*")

        if file_type == "pdf":
            reader = PyPDF2.PdfReader(file)
            text = "".join([page.extract_text() for page in reader.pages if page.extract_text()])
            st.text_area("Extracted Text", text[:500] + "..." if len(text) > 500 else text, height=150)

        elif file_type in ["xlsx", "xls"]:
            df = pd.read_excel(file)
            st.dataframe(df.head(5), use_container_width=True)

# --- Sidebar: Image Generation ---
st.sidebar.header("🎨 Generate Image")
image_prompt = st.sidebar.text_input("Enter image prompt")

def generate_image(prompt):
    response = openai.Image.create(
        prompt=prompt,
        n=1,
        size="512x512"
    )
    return response['data'][0]['url']

if st.sidebar.button("🖼️ Create Image") and image_prompt:
    st.sidebar.info("Generating image...")
    try:
        image_url = generate_image(image_prompt)
        st.image(image_url, caption="Generated Image", use_column_width=True)
    except Exception as e:
        st.sidebar.error(f"Image generation failed: {e}")

# --- Chatbot Assistant ---
st.subheader("💬 Ask the Assistant")
user_query = st.text_input("Type your question (GK, date/time, or file-related):")

def answer_query(query):
    # Handle basic date/time questions
    if "date" in query.lower():
        return f"📅 Today's date is {datetime.now().strftime('%A, %d %B %Y')}."
    elif "time" in query.lower():
        return f"⏰ Current time is {datetime.now().strftime('%I:%M %p')}."
    elif "how many files" in query.lower():
        return f"📁 You have uploaded {len(uploaded_files)} file(s)." if uploaded_files else "🚫 No files uploaded yet."
    else:
        # Use OpenAI for general knowledge
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": query}]
            )
            return response['choices'][0]['message']['content']
        except Exception as e:
            return f"⚠️ Unable to answer: {e}"

if user_query:
    st.markdown("**🤖 Assistant Response:**")
    st.write(answer_query(user_query))



# --------------------------------------------------------------------------------------------------------------

# import streamlit as st
# import pandas as pd
# import PyPDF2
# from datetime import datetime
# from openai import OpenAI

# # 🔐 OpenAI API Key
# client = OpenAI(api_key="")

# # 🌟 Page Setup
# st.set_page_config(page_title="Smart Assistant", layout="wide")
# st.title("🤖 Smart Assistant Dashboard")

# # --- Sidebar: File Upload ---
# st.sidebar.header("📂 Upload Files")
# uploaded_files = st.sidebar.file_uploader(
#     "Upload PDF or Excel files",
#     type=["pdf", "xlsx", "xls"],
#     accept_multiple_files=True
# )

# # --- Sidebar: Upload Status ---
# if uploaded_files:
#     st.sidebar.success(f"✅ {len(uploaded_files)} file(s) uploaded.")
# else:
#     st.sidebar.warning("⚠️ No files uploaded yet.")

# # --- Sidebar: Chunking Parameters ---
# st.sidebar.header("🧩 Chunking Settings")
# chunk_size = st.sidebar.slider("Chunk Size", 300, 2000, 1000, step=100)
# chunk_overlap = st.sidebar.slider("Chunk Overlap", 0, 500, 150, step=50)
# top_k = st.sidebar.slider("Top K Chunks", 1, 10, 5)

# # --- Sidebar: Image Generation ---
# st.sidebar.header("🎨 Generate Image")
# image_prompt = st.sidebar.text_input("Enter image prompt")

# if st.sidebar.button("🖼️ Create Image") and image_prompt:
#     try:
#         response = client.images.generate(
#             model="dall-e-3",
#             prompt=image_prompt,
#             n=1,
#             size="512x512"
#         )
#         image_url = response.data[0].url
#         st.image(image_url, caption="Generated Image", use_column_width=True)
#     except Exception as e:
#         st.sidebar.error(f"Image generation failed: {e}")

# # --- Main: File Summary ---
# texts = []
# if uploaded_files:
#     st.subheader("📦 Uploaded File Summary")
#     for file in uploaded_files:
#         file_type = file.name.split('.')[-1].lower()
#         st.markdown(f"**📄 {file.name}** — *{file_type.upper()}*")

#         if file_type == "pdf":
#             reader = PyPDF2.PdfReader(file)
#             text = "".join([page.extract_text() for page in reader.pages if page.extract_text()])
#             texts.append(text)
#             st.text_area("Extracted Text", text[:500] + "..." if len(text) > 500 else text, height=150)

#         elif file_type in ["xlsx", "xls"]:
#             df = pd.read_excel(file)
#             text = df.to_string()
#             texts.append(text)
#             st.dataframe(df.head(5), use_container_width=True)

# # --- Chatbot Assistant ---
# st.subheader("💬 Ask the Assistant")
# user_query = st.text_input("Type your question (GK, date/time, or file-related):")

# def react_prompt(query, context):
#     return (
#         "You are a helpful assistant. First, reason step-by-step to understand the user's question. "
#         "Then act by answering clearly. If the question is unrelated to the documents, use general knowledge.\n\n"
#         f"Context:\n{context}\n\nQuestion:\n{query}"
#     )

# def evaluate_response(response):
#     if not response or "I don't know" in response.lower() or len(response.strip()) < 10:
#         return False
#     return True

# if user_query:
#     # Handle basic questions
#     if "date" in user_query.lower():
#         st.write(f"📅 Today's date is {datetime.now().strftime('%A, %d %B %Y')}.")
#     elif "time" in user_query.lower():
#         st.write(f"⏰ Current time is {datetime.now().strftime('%I:%M %p')}.")
#     elif "how many files" in user_query.lower():
#         st.write(f"📁 You have uploaded {len(uploaded_files)} file(s)." if uploaded_files else "🚫 No files uploaded yet.")
#     else:
#         # Use OpenAI for document + general knowledge
#         context = "\n\n".join(texts[:top_k]) if texts else ""
#         prompt = react_prompt(user_query, context)

#         try:
#             response = client.chat.completions.create(
#                 model="gpt-3.5-turbo",
#                 messages=[{"role": "user", "content": prompt}]
#             )
#             answer = response.choices[0].message.content
#             if evaluate_response(answer):
#                 st.success("✅ Assistant Response:")
#                 st.write(answer)
#             else:
#                 st.warning("🤔 I couldn't find a confident answer. Try rephrasing or uploading more relevant files.")
#         except Exception as e:
#             st.error(f"⚠️ Error: {e}")
