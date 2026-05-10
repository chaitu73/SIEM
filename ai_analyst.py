import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

def generate_security_summary(logs):

    if not logs:
        return "No logs available for analysis."

    prompt = f"""
You are a SOC Security Analyst.

Analyze the following security logs:

{json.dumps(logs, indent=2)}

Provide:
1. Attack type detected
2. Risk level (Low/Medium/High/Critical)
3. A short summary
4. Prevention measures
5. Recommended SOC actions

Respond in professional format.
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        return response.json()["response"]

    except Exception as e:
        return f"LLM Error: {e}"