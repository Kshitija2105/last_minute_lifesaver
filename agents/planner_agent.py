import json, re, urllib.request

class PlannerAgent:
    def __init__(self, api_key: str):
        self.api_key = api_key

    def _call(self, prompt: str) -> str:
        body = json.dumps({"model": "nvidia/llama-3.1-nemotron-nano-8b-v1:free", "messages": [{"role": "user", "content": prompt}]}).encode()
        req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=body, headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.api_key}"}, method="POST")
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read())["choices"][0]["message"]["content"]

    def create_schedule(self, tasks, available_hours):
        prompt = f"Create a time-blocked schedule for these tasks: {json.dumps(tasks)}. Available hours: {available_hours}. Return ONLY JSON: {{\"schedule\":[{{\"time_block\":\"9:00-10:30\",\"task_id\":\"t1\",\"task_title\":\"title\",\"action\":\"what to do\",\"type\":\"work\",\"tips\":\"tip\"}}],\"today_tasks\":[\"t1\"],\"deferred_tasks\":[],\"motivational_message\":\"message\",\"focus_mode\":\"Pomodoro\"}}"
        try:
            return json.loads(re.sub(r"```json|```", "", self._call(prompt)).strip())
        except Exception as e:
            return {"error": str(e), "schedule": []}

    def replan(self, missed, remaining, available_hours):
        return {"recovery_plan": [], "what_to_drop": [], "recovery_message": "Keep going!", "emergency_mode": False}
