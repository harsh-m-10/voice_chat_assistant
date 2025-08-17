# app/llm_engine.py

import requests
import json
from typing import List, Dict, Callable

OLLAMA_API_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "jarvis"

def query_llm_stream(
    history: List[Dict[str, str]],
    on_token: Callable[[str], None] = None,
    on_token_stream: Callable[[str], None] = None
) -> str:
    payload = {
        "model": MODEL_NAME,
        "messages": history,
        "stream": True
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload, stream=True)
        response.raise_for_status()

        full_reply = ""
        for line in response.iter_lines(decode_unicode=True):
            if line:
                try:
                    part = json.loads(line)
                    token = part.get("message", {}).get("content", "")
                    if token:
                        full_reply += token
                        if on_token:
                            on_token(full_reply)
                        if on_token_stream:
                            on_token_stream(token)
                except json.JSONDecodeError:
                    continue

        return full_reply

    except Exception as e:
        return f"[Error] LLM failed: {str(e)}"
