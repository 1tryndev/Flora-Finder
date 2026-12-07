import streamlit as st

def input_form():
    st.header("🌹 Find Your Perfect Flowers")
    st.write(
        "Tell us about your preferences "
        "so we can find flowers that match your feelings. 𓁇𓁋")

    # ประเภทแนะนำ (ดอกเดี่ยว/ช่อ)
    st.subheader("1. รูปแบบดอกไม้")
    flower_type = st.radio("คุณต้องการดอกไม้รูปแบบไหน?",
        ["ดอกไม้ชนิดเดียว", "ช่อดอกไม้หลายชนิด", "ไม่จำกัด"],
        horizontal=True, index=None)
    st.divider()

    # โอกาสที่จะมอบให้
    st.subheader("2. โอกาสในการมอบดอกไม้")
    occasion = st.selectbox("คุณต้องการมอบดอกไม้เนื่องในโอกาสใด?",
    ["วันเกิด", "วันครบรอบ", "งานแต่งงาน", "งานรับปริญญา", "วันวาเลนไทน์", "ขอบคุณ", 
     "เยี่ยมผู้ป่วย", "แสดงความยินดี", "วันปีใหม่", "แค่อยากมอบให้", "เซอร์ไพรส์", "อื่น ๆ"], 
     index=None, placeholder="Choose an option")
    occasion_other = ""
    if occasion == "อื่น ๆ":
        occasion_other = st.text_input("โปรดระบุโอกาสอื่น ๆ", placeholder="เช่น วันพ่อ, วันแม่")

    # มอบดอกไม้ให้ใคร
    st.subheader("3. ผู้รับดอกไม้")
    recipient = st.selectbox("คุณต้องการมอบดอกไม้ให้ใคร?",
        ["คนรัก", "ครอบครัว", "เพื่อน", "เพื่อนร่วมงาน", "อาจารย์", "ตัวเอง", "อื่น ๆ"], 
        index=None, placeholder="Choose an option")
    recipient_other = ""
    if recipient == "อื่น ๆ":
        recipient_other = st.text_input("โปรดระบุผู้รับอื่น ๆ", placeholder="เช่น คุณพ่อ, คุณแม่")

    # ความหมายที่อยากจะสื่อ
    st.subheader("4. ความรู้สึกที่อยากจะสื่อ")
    meaning = st.multiselect("คุณต้องการสื่อสารความรู้สึกอะไรผ่านดอกไม้?",
        ["ความรัก", "ขอบคุณ", "มิตรภาพ", "ขอโทษ", "แสดงความยินดี", "แสดงความเสียใจ", 
         "ให้กำลังใจ", "ชื่นชม", "ความสุข", "ความหวังดี", "ความคิดถึง", "อื่น ๆ"])
    meaning_other = ""
    if "อื่น ๆ" in meaning:
        meaning_other = st.text_input("โปรดระบุความรู้สึกอื่น ๆ ที่ต้องการจะสื่อ", placeholder="เช่น ความประทับใจ, ความกตัญญู")
    st.divider()

    # Mood and Tone
    st.subheader("5. สไตล์")
    mood = st.selectbox("คุณต้องการดอกไม้สไตล์ใด?",
        ["โรแมนติก", "คลาสสิก", "หรูหรา", "เรียบง่าย/มินิมอล", "สดใส", "ธรรมชาติ", "วินเทจ", "โมเดิร์น", "ไม่มีสไตล์ที่ชอบเป็นพิเศษ", "อื่น ๆ"], 
        index=None, placeholder="Choose an option")
    mood_other = ""
    if mood == "อื่น ๆ":
        mood_other = st.text_input("โปรดระบุสไตล์อื่น ๆ ที่ต้องการ", placeholder="เช่น บูติก, ทรอปิคอล")

    # สีที่ชอบ
    st.subheader("6. สีดอกไม้")
    colour = st.multiselect("คุณต้องการดอกไม้สีใด?",
        ["สีแดง", "สีชมพู", "สีขาว", "สีเหลือง", "สีส้ม", "สีม่วง", "สีน้ำเงิน", "สีเขียว", "สีพาสเทล", "ไม่มีสีที่ชอบเป็นพิเศษ"])
    st.divider()

    # งบประมาณ
    st.subheader("7. งบประมาณ")
    unlimited_budget = st.checkbox("ไม่จำกัด")
    if unlimited_budget:
        budget_min = None
        budget_max = None
        st.info("ให้ AI เลือกดอกไม้โดยไม่จำกัดงบประมาณ")
    else:
        col1, col2 = st.columns(2)
        with col1:
            budget_min = st.number_input("งบประมาณขั้นต่ำ (บาท)", min_value=0, value=0, step=50)
        with col2:
            budget_max = st.number_input("งบประมาณสูงสุด (บาท)", min_value=0, value=1000, step=50)
        if budget_max < budget_min:
            st.error("งบประมาณสูงสุดต้องมากกว่างบประมาณขั้นต่ำ")

    # อยากได้อะไรเพิ่มเติม
    st.subheader("8. ความต้องการเพิ่มเติม")
    requirements = st.multiselect("คุณมีข้อกำหนดอะไรเพิ่มเติมหรือไม่? (Optional)",
        ["ดอกไม้ที่อยู่ได้นาน", "ดอกไม้ที่มีกลิ่นอ่อน", "ปลอดภัยสำหรับสัตว์เลี้ยง", "เหมาะสำหรับผู้ที่แพ้เกสรดอกไม้", "ดูแลรักษาง่าย", "ดอกไม้ตามฤดูกาล"])

    # โน้ตเพิ่มเติม
    st.subheader("9. รายละเอียดเพิ่มเติม")
    notes = st.text_area("รายละเอียดเพิ่มเติม (Optional)", placeholder="เช่น อยากได้ดอกไม้ขาวสีดำ, หาได้ตามท้องตลาด")

    submitted = st.button("ค้นหาดอกไม้ที่เหมาะกับฉัน 💐")

    if submitted:
        if occasion is None:
            st.error("กรุณาเลือกโอกาสในการมอบดอกไม้")
        elif recipient is None:
            st.error("กรุณาเลือกผู้รับดอกไม้")
        elif mood is None:
            st.error("กรุณาเลือกสไตล์ของดอกไม้")
        elif flower_type is None:
            st.error("กรุณาเลือกรูปแบบของดอกไม้")
        elif not unlimited_budget and budget_max < budget_min:
            st.error("กรุณาตรวจสอบงบประมาณ")
        elif "ไม่มีสีที่ชอบเป็นพิเศษ" in colour and len(colour) > 1:
            st.error("หากไม่มีสีที่ชอบเป็นพิเศษ กรุณาเลือกเพียงตัวเลือกเดียว")
        elif occasion == "อื่น ๆ" and not occasion_other.strip():
            st.error("กรุณาระบุโอกาสในการมอบดอกไม้")
        elif recipient == "อื่น ๆ" and not recipient_other.strip():
            st.error("กรุณาระบุผู้รับดอกไม้")
        elif "อื่น ๆ" in meaning and not meaning_other.strip():
            st.error("กรุณาระบุความหมายของดอกไม้")
        elif "อื่น ๆ" in mood and not mood_other.strip():
            st.error("กรุณาระบุสไตล์ของดอกไม้")
        else: 
            user_preferences = {
                "flower_type": flower_type,
                "occasion": occasion,
                "occasion_other": occasion_other,
                "recipient": recipient,
                "recipient_other": recipient_other,
                "meaning": meaning,
                "meaning_other": meaning_other,
                "mood": mood,
                "mood_other": mood_other,
                "colour": colour,
                "budget_min": budget_min,
                "budget_max": budget_max,
                "unlimited_budget": unlimited_budget,
                "requirements": requirements,
                "notes": notes
            }
            return user_preferences
    
    return None