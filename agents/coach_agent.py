import json, re, urllib.request

class CoachAgent:
    def __init__(self, api_key: str):
        self.api_key = api_key

    def _call(self, prompt: str) -> str:
        body = json.dumps({"model": "nvidia/llama-3.1-nemotron-nano-8b-v1:free", "messages": [{"role": "user", "content": prompt}]}).encode()
        req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=body, headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.api_key}"}, method="POST")
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read())["choices"][0]["message"]["content"]

    def get_guidance(self, task, context):
        prompt = f"Give coaching for this task: {task}. Return ONLY JSON: {{\"coach_message\":\"advice\",\"blockers\":[\"blocker\"],\"overcome\":[\"solution\"],\"energy_tip\":\"tip\",\"accountability_check\":\"question\"}}"
        try:
            return json.loads(re.sub(r"```json|```", "", self._call(prompt)).strip())
        except Exception as e:
            return {"error": str(e)}

    def get_immediate_actions(self, task, deadline):
        prompt = f"Break this task into micro-steps: {task}, deadline: {deadline}. Return ONLY JSON: {{\"start_now\":\"first action\",\"micro_steps\":[{{\"step\":1,\"action\":\"do this\",\"duration_minutes\":5,\"output\":\"result\"}}],\"time_estimate\":\"2 hours\",\"deadline_warning\":\"urgent\",\"procrastination_buster\":\"just start\"}}"
        try:
            return json.loads(re.sub(r"```json|```", "", self._call(prompt)).strip())
        except Exception as e:
            return {"error": str(e)}
