import streamlit as st
import pandas as pd
import PyPDF2
from datetime import datetime
import openai  # ✅ Correct import
from config import OPENAI_API_KEY

# 🔐 OpenAI API Key
openai.api_key = OPENAI_API_KEY 

# 🌗 Theme Toggle
theme = st.sidebar.radio("🖌️ Choose Theme", ["Light", "Dark"])

# 🎨 Dynamic CSS + Background
if theme == "Light":
    bg_color = "#fdfbfb"
    text_color = "#2c3e50"
    overlay = "rgba(255,255,255,0.8)"
else:
    bg_color = "#1c1c1c"
    text_color = "#f5f5f5"
    overlay = "rgba(0,0,0,0.7)"

st.markdown(f"""
<style>
    .stApp {{
        background-image: url("https://cdn.pixabay.com/photo/2020/04/17/16/35/robot-5058119_1280.jpg");
        background-size: cover;
        background-position: center;
        font-family: 'Segoe UI', sans-serif;
        color: {text_color};
    }}
    .block-container {{
        background-color: {overlay};
        padding: 2em;
        border-radius: 10px;
    }}
    h1, h2, h3 {{
        color: {text_color};
        text-shadow: 1px 1px 2px rgba(0,0,0,0.6);
    }}
    .stTextInput > div > input {{
        border-radius: 10px;
        border: 1px solid #9c27b0;
        background-color: #333;
        color: {text_color};
        padding: 0.5em;
    }}
    .stButton > button {{
        background-color: #8e24aa;
        color: white;
        border-radius: 10px;
        transition: 0.3s ease;
        font-weight: bold;
        padding: 0.4em 1em;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.3);
    }}
    .stButton > button:hover {{
        background-color: #6a1b9a;
        transform: scale(1.05);
    }}
</style>
""", unsafe_allow_html=True)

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


# --- Sidebar: Chunking Parameters ---

st.sidebar.header("🧩 Chunking Settings")
chunk_size = st.sidebar.slider("Chunk Size", 300, 2000, 1000, step=100)
chunk_overlap = st.sidebar.slider("Chunk Overlap", 0, 500, 150, step=50)
top_k = st.sidebar.slider("Top K Chunks", 1, 10, 5)


# --- Sidebar: Image Generation ---
st.sidebar.header("🎨 Generate Image")
image_prompt = st.sidebar.text_input("Enter image prompt")

if st.sidebar.button("🖼️ Create Image") and image_prompt:
    try:
        response = openai.Image.create(
            prompt=image_prompt,
            n=1,
            size="512x512"
        )
        image_url = response['data'][0]['url']
        # -----------------
        st.image(image_url, caption="Generated Image", use_container_width=True)
        # -----------------
    except Exception as e:
        st.sidebar.error(f"Image generation failed: {e}")


# --- Main: File Summary ---

texts = []
if uploaded_files:
    st.subheader("📦 Uploaded File Summary")
    for file in uploaded_files:
        file_type = file.name.split('.')[-1].lower()
        st.markdown(f"**📄 {file.name}** — *{file_type.upper()}*")

        if file_type == "pdf":
            reader = PyPDF2.PdfReader(file)
            text = "".join([page.extract_text() for page in reader.pages if page.extract_text()])
            texts.append(text)
            st.text_area("Extracted Text", text[:500] + "..." if len(text) > 500 else text, height=150)

        elif file_type in ["xlsx", "xls"]:
            df = pd.read_excel(file)
            text = df.to_string()
            texts.append(text)
            st.dataframe(df.head(5), use_container_width=True)


# --- Chatbot Assistant ---

st.subheader("💬 Ask the Assistant")
user_query = st.text_input("Type your question (GK, date/time, or file-related):")

def react_prompt(query, context):
    return (
        "You are a helpful assistant. First, reason step-by-step to understand the user's question. "
        "Then act by answering clearly. If the question is unrelated to the documents, use general knowledge.\n\n"
        f"Context:\n{context}\n\nQuestion:\n{query}"
    )


def evaluate_response(response):
    if not response or "I don't know" in response.lower() or len(response.strip()) < 10:
        return False
    return True

if user_query:
    # Handle basic questions
    if "date" in user_query.lower():
        st.write(f"📅 Today's date is {datetime.now().strftime('%A, %d %B %Y')}.")
    elif "time" in user_query.lower():
        st.write(f"⏰ Current time is {datetime.now().strftime('%I:%M %p')}.")
    elif "how many files" in user_query.lower():
        st.write(f"📁 You have uploaded {len(uploaded_files)} file(s)." if uploaded_files else "🚫 No files uploaded yet.")
    else:
        # Use OpenAI for document + general knowledge
        context = "\n\n".join(texts[:top_k]) if texts else ""
        prompt = react_prompt(user_query, context)

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}]
            )
            answer = response['choices'][0]['message']['content']
            if evaluate_response(answer):
                st.success("✅ Assistant Response:")
                st.write(answer)
            else:
                st.warning("🤔 I couldn't find a confident answer. Try rephrasing or uploading more relevant files.")
        except Exception as e:
            st.error(f"⚠️ Error: {e}")
