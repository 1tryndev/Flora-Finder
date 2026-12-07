import streamlit as st
from frontend.input import input_form

from backend.recommendation import get_recommendations
from frontend.output import display_recommendations, select_comparison

st.set_page_config(page_title="Flora Finder",
    page_icon="🌷͙֒",
    layout="wide")

# Title
st.title("°🌸⋆ Flora Finder ೃ࿔*･")
st.subheader("ให้ดอกไม้เป็นตัวแทนความรู้สึกของคุณ")
st.caption("Find the Flower That Speaks for You.")

st.write("ค้นหาดอกไม้ที่ใช่ เพื่อส่งต่อความรู้สึกดี ๆ ในทุกช่วงเวลาพิเศษ")
st.caption("Discover the perfect flowers for every occasion, feeling, and special person.")

st.success("Welcome to Flora Finder 💐")
st.write("Your personal AI flower recommendation assistant.")
st.divider()

st.write("การใช้งาน: กรุณากรอกแบบฟอร์มด้านล่างเพื่อระบุความต้องการของคุณ เมื่อส่งข้อมูลแล้ว AI จะทำการประมวลผลและแนะนำดอกไม้ที่เหมาะสมกับความต้องการของคุณ")
st.caption("Instructions: Please fill out the form below to provide your preferences. Once submitted, the AI will generate flower recommendations based on your input. The process may take a few moments, so please be patient.")
st.divider()

user_preferences = input_form()

if user_preferences:
    st.session_state.pop("recommendations", None)
    # st.success("บันทึกข้อมูลเรียบร้อย 🎉")
    # st.write(user_preferences)

    with st.spinner("กรุณารอสักครู่"):
        message = st.empty()
        with message.container():
            st.write("ระบบกำลังประมวลผลคำแนะนำดอกไม้ให้คุณ 🎴")
            st.caption("การประมวลผลใช้เวลาประมาณ 10 วินาที - 1 นาที ขึ้นอยู่กับความซับซ้อนของรายละเอียด")
        try:
            recommendations = get_recommendations(user_preferences)
        except Exception as e:
            st.warning("⚠️ ขณะนี้ระบบแนะนำขัดข้องชั่วคราว กรุณาลองใหม่อีกครั้งหรือกดรีเฟรชหน้าเว็บ")
            if st.button("🔄 ลองใหม่อีกครั้ง"):
                st.rerun()
            st.stop()
        # st.write(recommendations)
        message.empty()

    st.session_state["recommendations"] = recommendations

if "recommendations" in st.session_state:
    display_recommendations(st.session_state["recommendations"])
    select_comparison(st.session_state["recommendations"])

st.divider()
with st.expander(" ˚˖𓍢ִ໋❀ִֶָ.𓂃 Flora Finder ࣪ ִֶָ🦋་༘࿐"):
    st.write("จิรัชญา ศรีรักยิ้ม")
    st.write("PA 4: LLM Application")
