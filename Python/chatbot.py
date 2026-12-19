import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import streamlit as st

load_dotenv(override=True)
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except Exception:
        API_KEY = None
if not API_KEY:
    raise ValueError("Gemini API key not found.")

@st.cache_resource
def get_client():
    return genai.Client(api_key=API_KEY)

client = get_client()
def get_response_stream(message: str):
    try:
        response = client.models.generate_content_stream(
            model="gemini-3.8-flash",
            contents=message,
            config=types.GenerateContentConfig(
                thinking_config=types.ThinkingConfig(thinking_budget=0)
            ),
        )
        for chunk in response:
            if chunk.text:
                yield chunk.text
    except Exception as e:
        yield f"Error: {e}"
