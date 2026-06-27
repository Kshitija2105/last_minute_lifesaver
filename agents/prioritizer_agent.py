import json, re, urllib.request

class PrioritizerAgent:
    def __init__(self, api_key: str):
        self.api_key = api_key

    def _call(self, prompt: str) -> str:
        body = json.dumps({
            "model": "nvidia/llama-3.1-nemotron-nano-8b-v1:free",
            "messages": [{"role": "user", "content": prompt}]
        }).encode()
        req = urllib.request.Request(
            "https://openrouter.ai/api/v1/chat/completions",
            data=body,
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.api_key}"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read())
            return data["choices"][0]["message"]["content"]

    def process(self, raw_input: str) -> dict:
        prompt = f"""Extract tasks from this text and return ONLY valid JSON, no markdown:
Text: {raw_input}

Return this exact format:
{{"tasks":[{{"id":"t1","title":"task name","description":"details","deadline":"when","urgency":"high","effort_hours":1,"category":"work","why_it_matters":"consequence","first_step":"first action"}}],"summary":"one sentence","most_urgent":"t1"}}"""
        try:
            text = re.sub(r"```json|```", "", self._call(prompt)).strip()
            return json.loads(text)
        except Exception as e:
            return {"error": str(e), "tasks": [], "summary": "Could not process", "most_urgent": ""}
