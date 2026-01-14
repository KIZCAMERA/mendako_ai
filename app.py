from flask import Flask, render_template, request, jsonify
from ai.classifier import setup_gemini, classify_text
from memory.memory import save_record, summarize_recent
from ai.responder import generate_reply


app = Flask(__name__)

# Gemini 初期化（APIキーは環境変数推奨）
MODEL = setup_gemini("API key here")
print(MODEL)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_text = data["text"]

    # ① 分類
    try:
        classification = classify_text(MODEL, user_text)
    except Exception as e:
        print("classification error:", e)
        classification = {
            "emotion": [],
            "event": [],
            "action": [],
            "situation": [],
            "theme": []
        }
        
    # ② 保存（ここで生テキストは止まる）
    save_record(user_text, classification)

    # ③ 要約
    # summary = summarize_recent()

    # ④ 返信（分類結果のみ）
    reply = generate_reply(classification)


    return jsonify({
        "reply": reply
    })



if __name__ == "__main__":
    app.run(debug=True)
