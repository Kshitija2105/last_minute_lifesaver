from flask import Flask, render_template, request, jsonify
import os
from agents.planner_agent import PlannerAgent
from agents.prioritizer_agent import PrioritizerAgent
from agents.coach_agent import CoachAgent

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "lifesaver-secret-key-2026")

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/add-tasks", methods=["POST"])
def add_tasks():
    data = request.json
    raw_input = data.get("tasks", "")
    if not raw_input:
        return jsonify({"error": "No tasks provided"}), 400
    agent = PrioritizerAgent(GEMINI_API_KEY)
    result = agent.process(raw_input)
    return jsonify(result)

@app.route("/api/create-plan", methods=["POST"])
def create_plan():
    data = request.json
    agent = PlannerAgent(GEMINI_API_KEY)
    result = agent.create_schedule(data.get("tasks", []), data.get("available_hours", 8))
    return jsonify(result)

@app.route("/api/coach", methods=["POST"])
def coach():
    data = request.json
    agent = CoachAgent(GEMINI_API_KEY)
    result = agent.get_guidance(data.get("task", ""), data.get("context", ""))
    return jsonify(result)

@app.route("/api/replan", methods=["POST"])
def replan():
    data = request.json
    agent = PlannerAgent(GEMINI_API_KEY)
    result = agent.replan(data.get("missed", []), data.get("remaining", []), data.get("available_hours", 4))
    return jsonify(result)

@app.route("/api/quick-action", methods=["POST"])
def quick_action():
    data = request.json
    agent = CoachAgent(GEMINI_API_KEY)
    result = agent.get_immediate_actions(data.get("task", ""), data.get("deadline", ""))
    return jsonify(result)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False)
