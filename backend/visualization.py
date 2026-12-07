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
