import streamlit as st
from google import genai
from google.genai import types
from google.genai import errors

@st.cache_resource
def connect_gemini():
    api_key = st.secrets["GEMINI_API_KEY"]
    return genai.Client(api_key=api_key)

def generate_response(prompt):
    client = connect_gemini()
    config = types.GenerateContentConfig(response_mime_type="application/json",
        temperature=1)

    try:
        response = client.models.generate_content(model="gemini-3.5-flash-lite",
                                              contents=prompt, config=config)
        return response.text
    except errors.APIError as e:
        raise RuntimeError("เซิร์ฟเวอร์ AI ขัดข้องชั่วคราว กรุณากดลองใหม่อีกครั้งหรือรีเฟรชหน้าเว็บ") from e
    except Exception as e:
        raise RuntimeError("เกิดข้อผิดพลาดระหว่างประมวลผล กรุณากดลองใหม่อีกครั้งหรือรีเฟรชหน้าเว็บ") from e
