import pandas as pd
import re
# import matplotlib.pyplot as plt

def compare_price(price_text):
    if price_text is None or str(price_text) == "":
        return None
    numbers = re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", str(price_text))
    if not numbers:
        return None
    return float(numbers[0].replace(",", ""))

# ตารางเปรียบเทียบคำแนะนำดอกไม้
def compare_recommendations(recommendations):
    columns=["ชื่อดอกไม้", "ความหมาย", "สไตล์", "สีดอกไม้", "ราคาเริ่มต้น", "Matching Score"]
    flower_list = recommendations.get("recommendations", [])
    if not flower_list:
        return pd.DataFrame(columns=columns)

    data = []
    for flower in flower_list:
        data.append({
            "ชื่อดอกไม้": flower.get("flower_name_thai", ""),
            "ความหมาย": flower.get("meaning", ""),
            "สไตล์": flower.get("style", ""),
            "สีดอกไม้": flower.get("colour", ""),
            "ราคาเริ่มต้น": compare_price(flower.get("approximate_price_range", "")),
            "Matching Score": flower.get("matching_score", 0)
        })

    df = pd.DataFrame(data)
    return df

# # กราฟแท่งเปรียบเทียบ Matching Score ของคำแนะนำดอกไม้
# def plot_matching_score(recommendations):
#     flower_list = recommendations.get("recommendations", [])
#     if not flower_list:
#         return None

#     names = [flower.get("flower_name_thai", "") for flower in flower_list]
#     scores = [flower.get("matching_score", 0) for flower in flower_list]

#     plt.figure(figsize=(10, 6))
#     plt.bar(names, scores, color='skyblue')
#     plt.xlabel('ชื่อดอกไม้')
#     plt.ylabel('Matching Score')
#     plt.title('เปรียบเทียบ Matching Score ของคำแนะนำดอกไม้')
#     plt.xticks(rotation=45, ha='right')
#     plt.ylim(0, 100)
#     plt.tight_layout()
#     return plt



# รับข้อมูลจาก recommendation.py
# แปลงข้อมูลเป็นตารางโดยมีคอลัมน์ดังนี้: "ชื่อดอกไม้", "ความหมาย", "สไตล์" (ในกรณีที่เลือกไม่มี), "สีดอกไม้" (ในกรณีที่เลือกไม่มี), "ช่วงราคาโดยประมาณ", "Matching Score"
# แปลงข้อมูลเพื่อการเปรียบเทียบโดยใช้ DataFrame 
# or เปรียบเทียบด้วยกราฟแท่ง (Bar Chart) มีแกน X เป็นชื่อดอกไม้ แกน Y เป็น Matching Score หรือ field อื่น ๆ ที่ต้องการเปรียบเทียบ (ผู้ใช้สามารถเลือกได้)