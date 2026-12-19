import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")


def get_response(message):
    try:
        response = model.generate_content(message)
        return response.text

    except Exception as e:
        return f"Something went wrong: {str(e)}"
