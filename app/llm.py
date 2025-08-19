import requests

def get_llm_response(history):
    url = "http://localhost:1234/v1/chat/completions"
    headers = {"Content-Type": "application/json"}
    payload = {
        "messages": history,
        "temperature": 0.7,
        "max_tokens": 256
    }
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        result = response.json()
        return result['choices'][0]['message']['content'].strip()
    except Exception as e:
        print("LM Studio error:", e)
        return "I'm sorry, I couldn't generate a response right now."