import streamlit as st
from google import genai
from google.genai import types

@st.cache_resource
def connect_gemini():
    api_key = st.secrets["GEMINI_API_KEY"]
    return genai.Client(api_key=api_key)

def generate_response(prompt):
    client = connect_gemini()
    config = types.GenerateContentConfig(response_mime_type="application/json",
        temperature=1)
    response = client.models.generate_content(model="gemini-3.5-flash-lite",
                                              contents=prompt, config=config)
    return response.text