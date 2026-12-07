import json
import backend.gemini as gemini

# รับข้อมูลจากผู้ใช้ และให้แนะนำดอกไม้ที่เหมาะสมกับผลจาก user_preferences

def get_recommendations(user_preferences):
    prompt = f"""You are an expert in flowers with extensive knowledge of flowers from around the world, 
    but you are based and are giving flower recommendations in Thailand. 
    You are tasked with recommending flowers that match the user's preferences based on the user's preferences from {user_preferences}.
    
    Please provide 3 perspectives for flower selection as follows:
        1. The Perfect Pick: The flower that best meets all the user's needs, including their preferences and additional details (all items).
        2. The Classic Choice: The flower that is suitable for the occasion and recipient, and aligns with the feelings/meanings the user wants to convey.
        3. The Fancy Find: The flower that is unique, creative, and interesting while still being suitable for the user's preferences.
    
    For each flower recommendation, please provide the following details:
    - Flower Name (specify the main flower and any accompanying flowers) in Thai and English
    - Flower Meaning
    - why this flower is suitable for the user based on their preferences
    - composition (if applicable)
    - quantity (if applicable)
    - style (if applicable)
    - flower colour (if applicable)
    - approximate price range
    - care instructions and precautions
    - matching score (a score indicating how well the flower matches the user's preferences, which can be a number between 0 and 100, with 100 being the best match)
   
    Please provide the output in JSON format with the following structure:
    {{
        "recommendations": [
            {{
                "perspective": "The Perfect Pick",
                "flower_name_thai": "",
                "flower_name_english": "",
                "meaning": "",
                "reason": "",
                "composition": "",
                "quantity": "",
                "style": "",
                "colour": "",
                "approximate_price_range": "",
                "care_instructions_and_precautions": "",
                "matching_score": 0
            }},
            {{
                "perspective": "The Classic Choice",
                "flower_name_thai": "",
                "flower_name_english": "",
                "meaning": "",
                "reason": "",
                "composition": "",
                "quantity": "",
                "style": "",
                "colour": "",
                "approximate_price_range": "",
                "care_instructions_and_precautions": "",
                "matching_score": 0
            }},
            {{
                "perspective": "The Fancy Find",
                "flower_name_thai": "",
                "flower_name_english": "",
                "meaning": "",
                "reason": "",
                "composition": "",
                "quantity": "",
                "style": "",
                "colour": "",
                "approximate_price_range": "",
                "care_instructions_and_precautions": "",
                "matching_score": 0
            }}
        ]
    }}
    
    Additional instructions:
    - Consider all user's preferences and additional details when making recommendations.
    - If a field contains "อื่น ๆ" (Other), use the corresponding additional text field to understand the user's actual preference.
    - If a field is None or empty or no preference is specified, do not interpret it as a strict requirement.
    - If unlimited_budget is True, do not apply a budget limit. But if it is False, consider the budget range when making recommendations and strictly respect the user's specified budget range (including low maximum budget such as 5 THB).
      If realistic flowers at that exact price are limited in Thailand, state that clearly in the reason or approximate_price_range while staying faithful to the user's input.
    - If the user selects "ดอกไม้ชนิดเดียว", recommend a single flower type. If the user selects "ช่อดอกไม้หลายชนิด", recommend a flower bouquet combining multiple flower types. But if the user selects "ไม่จำกัด", you can recommend either a single flower type or a bouquet.
    - Provide realistic price ranges for the flowers in Thai Baht (THB) based on the current market in Thailand.
    - Respond primarily in Thai only. Use English only for relevant terms or English translations. Never include any other language under any circumstances.
    """

    print("กำลังส่ง Prompt ไปยัง Gemini...")
    
    result = gemini.generate_response(prompt)

    print("ได้รับคำตอบจาก Gemini แล้ว")
    print(result)

    result = result.strip()         # คลีนข้อความ
    if result.startswith("```json"):
        result = result[len("```json"):].strip()
    elif result.startswith("```"):
        result = result[len("```"):].strip()
    if result.endswith("```"):
        result = result[:-3].strip()

    return json.loads(result)




# ให้ Gemini API ช่วยสร้างคำตอบที่เหมาะสม โดยจะเสนอ 3 มุมมองในการเลือกดอกไม้ ดังนี้
    # 1. The Perfect Pick: ดอกไม้ที่ตอบโจทย์ทุกความต้องการของผู้ใช้มากที่สุด ซึ่งรวมถึงความต้องการและรายละเอียดเพิ่มเติม (ทั้งหมดทุกข้อ)
    # 2. The Classic Choice: ดอกไม้ที่เหมาะสมกับโอกาสและผู้รับ และตรงตามความรู้สึก/ความหมายที่อยากจะสื่อ
    # 3. The Fancy Find: ดอกไม้ที่ดูแปลกใหม่และน่าสนใจ 
# รับผลลัพธ์มาเก็บไว้กเป็น result ก่อน
# แสดงผลเป็นไพ่ 3 ใบ โดยแต่ละใบจะมีรายละเอียดดังนี้
# ด้านหน้า (อันนี้เป็นสิ่งที่ผู้ใช้จะเห็นก่อนกดดูรายละเอียด)
    # - ชื่อดอกไม้ (ระบุชนิดดอกไม้ด้วย ทั้งดอกไม้หลักและดอกไม้แซม)
    # - รูปภาพดอกไม้
    # - ความหมายของดอกไม้ (อธิบายสั้น ๆ ว่าแต่ละดอกหมายถึงอะไร)
    # - Matching Score (คะแนนความเหมาะสมกับผู้ใช้)
# ด้านหลัง (อันนี้เป็นสิ่งที่ผู้ใช้จะเห็นหลังจากกดไปที่ตัวไพ่เพื่อดูรายละเอียดเพิ่มเติม)
    # - รายละเอียดทั้งหมดที่มีในด้านหน้า
    # - จำนวนดอกไม้ (ในกรณีที่จำนวนมีผลต่อความหมาย)
    # - สไตล์ของดอกไม้ (ถ้ามี)
    # - สีของดอกไม้ (ถ้ามี)
    # - ช่วงราคาโดยประมาณ
    # - คำแนะนำ (การดูแลและข้อควรระวัง)
    # - รายละเอียดเพิ่มเติม (เกี่ยวกับดอกไม้)
