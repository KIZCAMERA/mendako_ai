import json
from datetime import datetime
from pathlib import Path

# 保存先ファイル
MEMORY_FILE = Path("memory/memory.jsonl")


def save_record(text, classification):
    """
    text : 元の入力文
    classification : classifier.py の結果（dict）
    """
    record = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "text": text,
        "emotion": classification.get("emotion", []),
        "event": classification.get("event", []),
        "action": classification.get("action", []),
        "situation": classification.get("situation", []),
        "theme": classification.get("theme", []),
        "intent": classification.get("intent", [])
    }

    MEMORY_FILE.parent.mkdir(exist_ok=True)

    with open(MEMORY_FILE, "a", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False)
        f.write("\n")


def load_all_records(limit=20):
    """
    過去の記録を新しい順で返す
    """
    if not MEMORY_FILE.exists():
        return []

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    records = [json.loads(line) for line in lines]
    return list(reversed(records[-limit:]))


def summarize_recent():
    """
    最近よく出ている感情・出来事をまとめる
    （AI②に渡す用）
    """
    records = load_all_records()

    emotion_count = {}
    event_count = {}

    for r in records:
        for e in r["emotion"]:
            emotion_count[e] = emotion_count.get(e, 0) + 1
        for ev in r["event"]:
            event_count[ev] = event_count.get(ev, 0) + 1

    return {
        "emotion": sorted(emotion_count, key=emotion_count.get, reverse=True),
        "event": sorted(event_count, key=event_count.get, reverse=True)
    }
