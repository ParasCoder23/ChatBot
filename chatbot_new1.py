# import streamlit as st
# from PyPDF2 import PdfReader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_community.embeddings import OpenAIEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain.chains.question_answering import load_qa_chain
# from langchain.chains.summarize import load_summarize_chain
# from langchain_community.chat_models import ChatOpenAI
# from langchain_core.documents import Document

# # 🔑 Add your OpenAI API key
# OPENAI_API_KEY = ""


# # 🧠 LLM setup
# llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, model_name="gpt-4", temperature=0)

# # Streamlit layout
# st.set_page_config(page_title="📄 Document QA Bot", layout="wide")
# st.title("🤖 Smart PDF Chatbot")

# with st.sidebar:
#     st.header("📂 Upload & Name PDF")
#     file = st.file_uploader("Upload your PDF file", type="pdf")
#     doc_name = st.text_input("📝 Name this document", value="Untitled")
#     show_summary = st.checkbox("📃 Generate summary on upload", value=True)

# if file is not None:
#     # 🔍 Read PDF
#     pdf_reader = PdfReader(file)
#     raw_text = "".join([page.extract_text() or "" for page in pdf_reader.pages])

#     # ✂️ Split text
#     splitter = RecursiveCharacterTextSplitter(
#         separators=["\n"],
#         chunk_size=800,
#         chunk_overlap=100,
#         length_function=len
#     )
#     chunks = splitter.split_text(raw_text)

#     # 🧾 Wrap chunks in Document objects
#     documents = [Document(page_content=chunk) for chunk in chunks]

#     # 🧬 Generate embeddings
#     embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
#     vector_store = FAISS.from_documents(documents, embeddings)

#     # 🧠 Summarize document
#     if show_summary:
#         with st.spinner("🔎 Summarizing..."):
#             summarize_chain = load_summarize_chain(llm, chain_type="stuff")
#             summary = summarize_chain.run(documents[:3])
#         st.subheader("📋 Document Summary")
#         st.write(summary)

#     # 💬 Question input
#     question = st.text_input("Ask a question from the document:")

#     # 🔁 Session-based chat history
#     if "chat_history" not in st.session_state:
#         st.session_state.chat_history = []

#     if question:
#         with st.spinner("💡 Thinking..."):
#             matched_docs = vector_store.similarity_search(question, k=5)

#             system_prompt = (
#                 "You are a smart assistant. Use only the document context to answer. "
#                 "Think step-by-step and respond clearly. If you lack enough info, say so."
#             )
#             full_prompt = f"{system_prompt}\n{question}"

#             # Chain QA
#             qa_chain = load_qa_chain(llm, chain_type="stuff", verbose=False)
#             response = qa_chain.run(input_documents=matched_docs, question=full_prompt)

#         # 🧠 Response feedback
#         if "I don't know" in response.lower() or len(response.strip()) < 20:
#             st.warning("⚠️ The answer might be incomplete.")
#         else:
#             st.subheader("📝 Answer")
#             st.write(response)

#         # 💾 Save to history
#         st.session_state.chat_history.append({"question": question, "answer": response})

#         # 📎 Show source chunks
#         with st.expander("🧩 Contextual Chunks"):
#             for i, doc in enumerate(matched_docs):
#                 st.markdown(f"**Chunk {i+1}:**\n{doc.page_content}")

#     # 🕑 Chat History Display
#     if st.session_state.chat_history:
#         st.markdown("---")
#         st.subheader("📜 Previous Questions")
#         for entry in reversed(st.session_state.chat_history):
#             st.markdown(f"**Q:** {entry['question']}")
#             st.markdown(f"**A:** {entry['answer']}")



# ---------------------------------------------------------------------------------------------------------

# import streamlit as st
# from PyPDF2 import PdfReader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_community.embeddings import OpenAIEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain.chains.question_answering import load_qa_chain
# from langchain_community.chat_models import ChatOpenAI
# from langchain_core.documents import Document

# # 🔐 Your OpenAI key here

# # 🧠 LLM Initialization
# llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, model_name="gpt-4", temperature=0)

# st.set_page_config(page_title="📚 Context-Aware Chatbot", layout="wide")
# st.title("🤖 Smart PDF Chatbot")

# # 🧾 Sidebar Controls
# with st.sidebar:
#     st.header("⚙️ Settings & Upload")
#     file = st.file_uploader("Upload PDF", type="pdf")
#     chunk_size = st.slider("Chunk Size", 300, 2000, 800, step=100)
#     chunk_overlap = st.slider("Chunk Overlap", 0, 500, 100, step=50)
#     top_k = st.slider("Top K Matches", 1, 10, 5)
#     doc_label = st.text_input("📄 Document Name", "Unnamed Document")

# # 🔁 Chat memory
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# # 📘 Read + Chunk Document
# if file is not None:
#     pdf_reader = PdfReader(file)
#     raw_text = "".join([page.extract_text() or "" for page in pdf_reader.pages])

#     text_splitter = RecursiveCharacterTextSplitter(
#         chunk_size=chunk_size,
#         chunk_overlap=chunk_overlap,
#         separators=["\n"],
#         length_function=len
#     )
#     chunks = text_splitter.split_text(raw_text)
#     documents = [Document(page_content=chunk) for chunk in chunks]

#     # 🔍 Embeddings + Vector Store
#     embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
#     vector_store = FAISS.from_documents(documents, embeddings)

#     # 💬 Ask a Question
#     st.subheader("Ask a Question")
#     user_question = st.text_input("💬 Your question")

#     if user_question:
#         # 🧠 Build conversational prompt with memory
#         previous_context = "\n".join(
#             [f"Q: {entry['question']}\nA: {entry['answer']}" for entry in st.session_state.chat_history]
#         )
#         system_prompt = (
#             "You are a helpful assistant using only document context. Answer clearly and concisely. "
#             "If context is missing, say so. Use past interactions if useful:\n"
#             f"{previous_context}"
#         )
#         final_prompt = f"{system_prompt}\nUser Question: {user_question}"

#         # 🔄 Search & Response
#         with st.spinner("🔎 Searching document and generating answer…"):
#             matched_docs = vector_store.similarity_search(user_question, k=top_k)
#             qa_chain = load_qa_chain(llm, chain_type="stuff", verbose=False)
#             response = qa_chain.run(input_documents=matched_docs, question=final_prompt)

#         # 🔍 Response Evaluation
#         if "I don't know" in response.lower() or len(response.strip()) < 10:
#             st.warning("⚠️ Response may lack sufficient context.")
#         else:
#             st.subheader("📝 Answer")
#             st.write(response)

#         # 💾 Save Chat History
#         st.session_state.chat_history.append({"question": user_question, "answer": response})

#         # 📎 Expandable Context Chunks
#         with st.expander("📚 Contextual Chunks Used"):
#             for i, doc in enumerate(matched_docs):
#                 st.markdown(f"**Chunk {i+1}:**\n{doc.page_content}")

# # 📜 Display Chat History
# if st.session_state.chat_history:
#     st.subheader("📜 Previous Interactions")
#     for entry in reversed(st.session_state.chat_history):
#         st.markdown(f"**Q:** {entry['question']}")
#         st.markdown(f"**A:** {entry['answer']}")


# ------------------------------------------------------------------------------------------------------------

# import streamlit as st
# from PyPDF2 import PdfReader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_community.embeddings import OpenAIEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain.chains.question_answering import load_qa_chain
# from langchain_community.chat_models import ChatOpenAI
# from langchain_core.documents import Document
# from openai import OpenAI
# import openai

# # 🔐 Your OpenAI key here

# # 🧠 LLM Initialization
# llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, model_name="gpt-4", temperature=0)

# # 🖼️ Image generation function
# def generate_image(prompt):
#     response = openai.Image.create(
#         prompt=prompt,
#         n=1,
#         size="512x512"
#     )
#     return response['data'][0]['url']

# # 🧠 Streamlit UI
# st.set_page_config(page_title="📚 Context-Aware Chatbot", layout="wide")
# st.title("🤖 Smart PDF Chatbot with Image Generation")

# # 🧾 Sidebar Controls
# with st.sidebar:
#     st.header("⚙️ Settings & Upload")
#     file = st.file_uploader("Upload PDF", type="pdf")
#     chunk_size = st.slider("Chunk Size", 300, 2000, 800, step=100)
#     chunk_overlap = st.slider("Chunk Overlap", 0, 500, 100, step=50)
#     top_k = st.slider("Top K Matches", 1, 10, 5)
#     doc_label = st.text_input("📄 Document Name", "Unnamed Document")
#     enable_image = st.checkbox("🖼️ Generate image from answer", value=False)

# # 🔁 Chat memory
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# # 📘 Read + Chunk Document
# if file is not None:
#     pdf_reader = PdfReader(file)
#     raw_text = "".join([page.extract_text() or "" for page in pdf_reader.pages])

#     text_splitter = RecursiveCharacterTextSplitter(
#         chunk_size=chunk_size,
#         chunk_overlap=chunk_overlap,
#         separators=["\n"],
#         length_function=len
#     )
#     chunks = text_splitter.split_text(raw_text)
#     documents = [Document(page_content=chunk) for chunk in chunks]

#     # 🔍 Embeddings + Vector Store
#     embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
#     vector_store = FAISS.from_documents(documents, embeddings)

#     # 💬 Ask a Question
#     st.subheader("Ask a Question")
#     user_question = st.text_input("💬 Your question")

#     if user_question:
#         # 🧠 Build conversational prompt with memory
#         previous_context = "\n".join(
#             [f"Q: {entry['question']}\nA: {entry['answer']}" for entry in st.session_state.chat_history]
#         )
#         system_prompt = (
#             "You are a helpful assistant using only document context. Answer clearly and concisely. "
#             "If context is missing, say so. Use past interactions if useful:\n"
#             f"{previous_context}"
#         )
#         final_prompt = f"{system_prompt}\nUser Question: {user_question}"

#         # 🔄 Search & Response
#         with st.spinner("🔎 Searching document and generating answer…"):
#             matched_docs = vector_store.similarity_search(user_question, k=top_k)
#             qa_chain = load_qa_chain(llm, chain_type="stuff", verbose=False)
#             response = qa_chain.run(input_documents=matched_docs, question=final_prompt)

#         # ✂️ Concise Answer Check
#         if "I don't know" in response.lower() or len(response.strip()) < 10:
#             st.warning("⚠️ Response may lack sufficient context.")
#         else:
#             st.subheader("📝 Answer")
#             st.write(response)

#             # 🖼️ Optional Image Generation
#             if enable_image:
#                 with st.spinner("🎨 Generating image..."):
#                     image_url = generate_image(response)
#                     st.image(image_url, caption="Generated Image", use_column_width=True)

#         # 💾 Save Chat History
#         st.session_state.chat_history.append({"question": user_question, "answer": response})

#         # 📎 Expandable Context Chunks
#         with st.expander("📚 Contextual Chunks Used"):
#             for i, doc in enumerate(matched_docs):
#                 st.markdown(f"**Chunk {i+1}:**\n{doc.page_content}")

# # 📜 Display Chat History
# if st.session_state.chat_history:
#     st.subheader("📜 Previous Interactions")
#     for entry in reversed(st.session_state.chat_history):
#         st.markdown(f"**Q:** {entry['question']}")
#         st.markdown(f"**A:** {entry['answer']}")


# -----------------------------------------------------------------------------------------------------------

# import streamlit as st
# from PyPDF2 import PdfReader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_community.embeddings import OpenAIEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain.chains.question_answering import load_qa_chain
# from langchain_community.chat_models import ChatOpenAI
# from langchain_core.documents import Document
# import torch
# from diffusers import StableDiffusionPipeline
# import speech_recognition as sr

# # 🔐 API Keys
# OPENAI_API_KEY = ""
# llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, model_name="gpt-4", temperature=0)

# # 🖼️ Local Image Generation (Stable Diffusion)
# @st.cache_resource
# def load_diffuser_model():
#     return StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5").to("cuda" if torch.cuda.is_available() else "cpu")

# def generate_local_image(prompt):
#     pipe = load_diffuser_model()
#     image = pipe(prompt).images[0]
#     return image

# # 🎨 Custom UI Styling
# st.markdown("""
#     <style>
#     /* Background and font */
#     .stApp {
#         background: linear-gradient(to right, #e0f7fa, #fce4ec);
#         font-family: 'Segoe UI', sans-serif;
#         color: #2c3e50;
#     }

#     /* Headers */
#     h1, h2, h3 {
#         color: #6a1b9a;
#         text-shadow: 1px 1px 2px #ccc;
#     }

#     /* Buttons */
#     .stButton > button {
#         background: linear-gradient(to right, #8e24aa, #3949ab);
#         color: white;
#         border-radius: 10px;
#         border: none;
#         padding: 0.5em 1em;
#         font-weight: bold;
#         transition: all 0.3s ease;
#         box-shadow: 2px 2px 5px rgba(0,0,0,0.2);
#     }

#     .stButton > button:hover {
#         background: linear-gradient(to right, #7b1fa2, #303f9f);
#         transform: scale(1.05);
#         box-shadow: 3px 3px 8px rgba(0,0,0,0.3);
#     }

#     /* Text input */
#     .stTextInput > div > input {
#         border-radius: 10px;
#         border: 1px solid #9c27b0;
#         padding: 0.4em;
#         background-color: #f3e5f5;
#         color: #4a148c;
#     }

#     /* Sidebar */
#     .css-1d391kg {
#         background-color: #fce4ec !important;
#     }

#     /* Expander */
#     .stExpander {
#         background-color: #f3e5f5;
#         border-radius: 10px;
#         padding: 0.5em;
#         box-shadow: 1px 1px 5px rgba(0,0,0,0.1);
#     }

#     /* Markdown text */
#     .markdown-text-container {
#         color: #4a148c;
#     }
# </style>

# """, unsafe_allow_html=True)

# # 🧠 App Layout
# st.set_page_config(page_title="📚 AI Chatbot with Voice & Image", layout="wide")
# st.title("🤖 Smart PDF Chatbot with Voice, Image & Transcript")

# # 🧾 Sidebar Controls
# with st.sidebar:
#     st.header("⚙️ Settings & Upload")
#     files = st.file_uploader("Upload PDFs", type="pdf", accept_multiple_files=True)
#     chunk_size = st.slider("Chunk Size", 300, 2000, 800, step=100)
#     chunk_overlap = st.slider("Chunk Overlap", 0, 500, 100, step=50)
#     top_k = st.slider("Top K Matches", 1, 10, 5)
#     enable_image = st.checkbox("🖼️ Generate image from answer", value=False)
#     enable_voice = st.checkbox("🎙️ Use voice input", value=False)

# # 🔁 Chat memory
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# # 📘 Read + Chunk Documents
# if files:
#     raw_text = ""
#     for file in files:
#         pdf_reader = PdfReader(file)
#         raw_text += "".join([page.extract_text() or "" for page in pdf_reader.pages])

#     text_splitter = RecursiveCharacterTextSplitter(
#         chunk_size=chunk_size,
#         chunk_overlap=chunk_overlap,
#         separators=["\n"],
#         length_function=len
#     )
#     chunks = text_splitter.split_text(raw_text)
#     documents = [Document(page_content=chunk) for chunk in chunks]

#     # 🔍 Embeddings + Vector Store
#     embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
#     vector_store = FAISS.from_documents(documents, embeddings)

#     # 💬 Ask a Question
#     st.subheader("💬 Ask a Question")

#     # 🎙️ Voice Input
#     if enable_voice:
#         st.info("🎙️ Speak your question (requires mic access)")
#         recognizer = sr.Recognizer()
#         with sr.Microphone() as source:
#             st.write("Listening...")
#             audio = recognizer.listen(source, timeout=5)
#         try:
#             user_question = recognizer.recognize_google(audio)
#             st.success(f"🗣️ You said: {user_question}")
#         except Exception as e:
#             st.error(f"Voice recognition failed: {e}")
#             user_question = ""
#     else:
#         user_question = st.text_input("Type your question here")

#     if user_question:
#         previous_context = "\n".join(
#             [f"Q: {entry['question']}\nA: {entry['answer']}" for entry in st.session_state.chat_history]
#         )
#         system_prompt = (
#             "You are a helpful assistant using only document context. Answer clearly and concisely. "
#             "Use past interactions if useful:\n"
#             f"{previous_context}"
#         )
#         final_prompt = f"{system_prompt}\nUser Question: {user_question}"

#         with st.spinner("🔎 Searching document and generating answer…"):
#             matched_docs = vector_store.similarity_search(user_question, k=top_k)
#             qa_chain = load_qa_chain(llm, chain_type="stuff", verbose=False)
#             response = qa_chain.run(input_documents=matched_docs, question=final_prompt)

#         if "I don't know" in response.lower() or len(response.strip()) < 10:
#             st.warning("⚠️ Response may lack sufficient context.")
#         else:
#             st.subheader("📝 Answer")
#             st.write(response)

#             # 🖼️ Optional Image Generation
#             if enable_image:
#                 with st.spinner("🎨 Generating image..."):
#                     image = generate_local_image(response)
#                     st.image(image, caption="Generated Image", use_column_width=True)

#         # 💾 Save Chat History
#         st.session_state.chat_history.append({"question": user_question, "answer": response})

#         # 📎 Expandable Context Chunks
#         with st.expander("📚 Contextual Chunks Used"):
#             for i, doc in enumerate(matched_docs):
#                 st.markdown(f"**Chunk {i+1}:**\n{doc.page_content}")

# # 📜 Display Chat History
# if st.session_state.chat_history:
#     st.subheader("📜 Previous Interactions")
#     for entry in reversed(st.session_state.chat_history):
#         st.markdown(f"**Q:** {entry['question']}")
#         st.markdown(f"**A:** {entry['answer']}")

#     # 📥 Download Transcript
#     transcript = "\n\n".join([f"Q: {entry['question']}\nA: {entry['answer']}" for entry in st.session_state.chat_history])
#     st.download_button("📥 Download Transcript", data=transcript, file_name="chat_transcript.txt", mime="text/plain")


# --------------------------------------------------------------------------------------------------------------

