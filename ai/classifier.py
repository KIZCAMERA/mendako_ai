import json
import google.generativeai as genai
from ai.labels import EMOTIONS, EVENTS, ACTIONS, CONTEXTS, THEMES




def setup_gemini(api_key: str):
    genai.configure(api_key=api_key)

    model = genai.GenerativeModel(
        model_name="models/gemini-2.5-flash"
    )
    return model


def classify_text(model, text: str) -> dict:
    if model is None:
        return {
            "emotion": [],
            "event": [],
            "action": []
        }

    prompt = f"""
あなたは文章を分類するAIです。
アドバイスや返事は絶対に書かないでください。

次の文章を読み、
下のリストの中から当てはまるものだけを選んでください。
新しい言葉は作らないでください。

【感情】
{EMOTIONS}

【出来事】
{EVENTS}

【行動】
{ACTIONS}

【状況】
{CONTEXTS}

【テーマ】
{THEMES}


出力は必ず次のJSON形式のみで返してください。

{{
  "emotion": [],
  "event": [],
  "action": [],
  "situation": [],
  "intent": []
}}

文章：
{text}
"""


    response = model.generate_content(prompt)
    raw = response.text.strip()

    start = raw.find("{")
    end = raw.rfind("}")

    if start == -1 or end == -1:
        return {
            "emotion": [],
            "event": [],
            "action": []
        }

    json_text = raw[start:end + 1]

    try:
        return json.loads(json_text)
    except json.JSONDecodeError:
        return {
            "emotion": [],
            "event": [],
            "action": []
        }