# Last-Minute Life Saver 🎯

An AI-powered productivity companion that doesn't just remind you — it **acts**.
Built for the Vibe2Ship Hackathon (Coding Ninjas x Google).

## What it does

- **Dump all your tasks** in plain English — deadlines, assignments, meetings, bills
- **AI Prioritizer Agent** extracts, categorizes, and urgency-ranks every task
- **AI Planner Agent** builds an optimal time-blocked schedule for your day
- **AI Coach Agent** gives you micro-steps, procrastination busters, and real-time guidance
- **Re-plan mode** when things slip — adapts your schedule on the fly

## Tech Stack

- **Backend:** Python / Flask
- **AI:** Google Gemini 2.0 Flash (via google-generativeai)
- **Frontend:** Vanilla JS + CSS (no framework, fast load)
- **Deployment:** Google Cloud Run

## Local Setup

### Prerequisites
- Python 3.11+
- A Gemini API key (get one at https://aistudio.google.com)

### Steps

```bash
# 1. Clone the repo
git clone <your-repo-url>
cd last-minute-lifesaver

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set environment variables
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# 5. Run the app
export GEMINI_API_KEY=your_key_here
python app.py
```

App will be available at http://localhost:8080

## Deploy to Google Cloud Run

### Prerequisites
- Google Cloud account
- `gcloud` CLI installed and authenticated

```bash
# 1. Set your project
gcloud config set project YOUR_PROJECT_ID

# 2. Enable required APIs
gcloud services enable run.googleapis.com containerregistry.googleapis.com

# 3. Build and deploy
gcloud run deploy last-minute-lifesaver \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GEMINI_API_KEY=your_key_here,SECRET_KEY=your-secret

# 4. Get your deployment URL
gcloud run services describe last-minute-lifesaver --region us-central1 --format='value(status.url)'
```

## Project Structure

```
last-minute-lifesaver/
├── app.py                    # Flask application & API routes
├── agents/
│   ├── prioritizer_agent.py  # Extracts & prioritizes tasks from natural language
│   ├── planner_agent.py      # Creates time-blocked schedules & recovery plans
│   └── coach_agent.py        # Provides coaching, micro-steps & immediate actions
├── templates/
│   └── index.html            # Full single-page UI
├── requirements.txt
├── Dockerfile
└── README.md
```

## Agentic Architecture

Three specialized AI agents work in a pipeline:

1. **PrioritizerAgent** — Parses natural language task dumps, extracts structured tasks with urgency scores
2. **PlannerAgent** — Creates optimized time-blocked schedules; re-plans when tasks are missed
3. **CoachAgent** — Provides task-specific micro-steps, procrastination busters, and accountability checks

## Google Technologies Used

- Google Gemini 2.0 Flash API
- Google AI Studio (development & testing)
- Google Cloud Run (deployment)
