# app/chat_manager.py

import json
from pathlib import Path
from typing import List, Dict

HISTORY_PATH = Path("data/history.json")

class ChatManager:
    def __init__(self):
        self.history: List[Dict[str, str]] = []
        self._load()

    def _load(self):
        if HISTORY_PATH.exists():
            try:
                with open(HISTORY_PATH, "r", encoding="utf-8") as f:
                    self.history = json.load(f)
            except json.JSONDecodeError:
                self.history = []

    def add_user_message(self, message: str):
        self.history.append({"role": "user", "content": message})
        self._save()

    def add_assistant_message(self, message: str):
        self.history.append({"role": "assistant", "content": message})
        self._save()

    def get_history(self) -> List[Dict[str, str]]:
        return self.history

    def _save(self):
        HISTORY_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(HISTORY_PATH, "w", encoding="utf-8") as f:
            json.dump(self.history, f, indent=2)
