import streamlit as st
from openai import OpenAI
import os

# Set your OpenAI API key
# You can use st.secrets["OPENAI_API_KEY"] if deploying on Streamlit Cloud
OPENAI_API_KEY = "" #Pass your key here 
client = OpenAI(api_key=OPENAI_API_KEY)

# Streamlit UI
st.set_page_config(page_title="AI Image Generator", page_icon="🎨")
st.title("🎨 AI Image Generator with OpenAI")

# Prompt input
prompt = st.text_input("Enter your image prompt:", placeholder="A surreal landscape with floating islands")

# Model and size selection
model_choice = st.selectbox("Choose model:", ["dall-e-3", "dall-e-2"])
size_choice = st.selectbox("Image size:", ["1024x1024", "512x512", "256x256"])

# Generate button
if st.button("Generate Image") and prompt:
    with st.spinner("Generating image..."):
        try:
            response = client.images.generate(
                model=model_choice,
                prompt=prompt,
                n=1,
                size=size_choice
            )
            image_url = response.data[0].url
            st.image(image_url, caption="Generated Image", use_column_width=True)
            st.markdown(f"[🔗 Download Image]({image_url})", unsafe_allow_html=True)
        except Exception as e:
            st.error(f"❌ Error: {e}")
