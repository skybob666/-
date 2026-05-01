import requests
import json

def llm_analyze(text):
    prompt = f"""
    你是民事检察助手，仅返回JSON，不要多余内容。
    分析判决书，提取：案由、程序、是否公告送达、监督线索。
    文书：{text[:4500]}
    """
    try:
        resp = requests.post(
            "https://api.deepseek.com/v1/chat/completions",
            headers={
                "Content-Type": "application/json",
                "Authorization": "Bearer sk-6a310239592f4aa2905266b452f4a5b9"
            },
            json={
                "model": "deepseek-chat",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.1
            }
        )
        return json.loads(resp.json()["choices"][0]["message"]["content"])
    except:
        return {"clues": [], "error": "模型暂时不可用"}