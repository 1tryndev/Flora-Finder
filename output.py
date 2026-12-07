import streamlit as st
from backend.visualization import compare_recommendations

@st.dialog("🌷 Flower Details")
def show_flower_details(flower):

    st.title(flower.get("flower_name_thai", ""))
    st.subheader(flower.get("flower_name_english", ""))

    st.metric("Matching Score",
        f'{flower.get("matching_score", 0)}/100')

    st.divider()

    st.subheader("🌼 Flower Meaning")
    st.write(flower.get("meaning", ""))

    st.subheader("🍀 Why This Flower?")
    st.write(flower.get("reason", ""))

    st.subheader("📜 Composition")
    st.write(flower.get("composition", ""))

    st.subheader("🧮 Quantity")
    st.write(flower.get("quantity", ""))

    st.subheader("🎀 Style")
    st.write(flower.get("style", ""))

    st.subheader("🎨 Colour")
    st.write(flower.get("colour", ""))

    st.subheader("💸 Approximate Price")
    st.write(flower.get("approximate_price_range", ""))

    st.subheader("🪴 Care Instructions & Precautions")
    st.write(flower.get("care_instructions_and_precautions", ""))

# แสดงผลคำแนะนำดอกไม้ในรูปแบบการ์ด
def display_recommendations(recommendations):
    flower_list = recommendations.get("recommendations", [])

    if not flower_list:
        st.warning("ไม่พบคำแนะนำดอกไม้")
        return

    st.header("🌷 Your Flower Recommendations")

    columns = st.columns(3)

    for index, flower in enumerate(flower_list):
        with columns[index % 3]:
            perspective = flower.get("perspective", "")

            with st.container(border=True):
                st.subheader(perspective)
                st.title(flower.get("flower_name_thai", ""))
                st.caption(flower.get("flower_name_english", ""))
                st.metric("Matching Score", f'{flower.get("matching_score", 0)}/100')

                st.write("**Meaning**")
                st.write(flower.get("meaning", ""))

                st.write("**Why this flower?**")
                st.write(flower.get("reason", ""))

                st.write("**Approximate Price**")
                st.write(flower.get("approximate_price_range", ""))

                if st.button(
                    "More Details",
                    key=f"details_{index}",
                    use_container_width=True):
                    show_flower_details(flower)

    st.caption("หมายเหตุ: คำแนะนำทั้งหมดเป็นการประมวลผลความต้องการของผู้ใช้โดย AI"
            "เพื่อสร้างคำแนะนำดอกไม้ให้เหมาะสมกับแต่ละบริบท โปรดตรวจสอบข้อมูลอีกครั้งก่อนตัดสินใจ"
            "โดยเฉพาะด้านราคา ซึ่งอาจเปลี่ยนแปลงตามชนิดดอกไม้ ฤดูกาล และร้านค้า")

# ------------------------------------------------------------------

def select_comparison(recommendations):
    st.divider()
    st.subheader("การเปรียบเทียบคำแนะนำเพิ่มเติม")

    # col1, col2 = st.columns(2)
    # with col1:
    compare_table = st.button("📋 ดูตารางเปรียบเทียบ")
    # with col2:
    #     compare_chart = st.toggle("📊 ดูกราฟ Matching Score")
    
    if compare_table:
        st.write("ตารางเปรียบเทียบดอกไม้ทั้ง 3 แบบ")
        df = compare_recommendations(recommendations)
        st.dataframe(df, use_container_width=True, hide_index=True)
        csv_data = df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(label="📥 ดาวน์โหลดตารางเปรียบเทียบ", data = csv_data, file_name="flower_comparison.csv")
    # if compare_chart:
    #     st.write("กราฟเปรียบเทียบ Matching Score")
    #     fig = plot_matching_score(recommendations)
    #     if fig is not None:
    #         st.pyplot(fig)