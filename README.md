# FitBot AI – Smart Gym Assistant Chatbot

FitBot AI is a ChatGPT-style gym assistant web application built with **HTML, CSS, JavaScript, and Python Flask**. It helps gym members with workout planning, exercise techniques, healthy nutrition suggestions, weight management, weekly workout schedules, and common gym FAQs, personalized by a member's **age, fitness goal, and experience level**.

## Project Folder Structure

```text
fitbot_ai/
├── app.py                      # Flask server, session state, and REST API routes
├── requirements.txt            # Python dependency (Flask)
├── README.md                   # Documentation and run instructions
├── services/
│   ├── __init__.py
│   ├── fitness_data.py         # Workout planner, exercise library, weekly plans, nutrition & FAQs
│   └── ai_engine.py            # Built-in rule-based engine + optional external AI API hook
├── static/
│   ├── css/
│   │   └── style.css           # Black, dark grey & green responsive ChatGPT-style UI
│   └── js/
│       └── app.js              # Chat interaction, welcome screen, sidebar actions & profile form
├── templates/
│   └── index.html              # Single-page ChatGPT-style interface with sidebar & welcome screen
└── tests/
    ├── __init__.py
    └── test_app.py             # Automated unit & endpoint tests
```

## Features

1. **Workout Planner** — Generates workout routines tailored to your fitness goal (`Muscle Gain`, `Weight Loss`, `Strength`, `General Fitness`), age, and experience level (`Beginner`, `Intermediate`, `Advanced`).
2. **Exercise Guide** — Explains exercises, targeted muscle groups, step-by-step technique, sets, reps, and rest times.
3. **Nutrition Assistant** — Provides general healthy eating suggestions, protein ideas, and hydration tips.
4. **Weight Management** — Shares safe, realistic guidance for weight loss and muscle gain.
5. **Weekly Workout Schedule** — Builds 7-day weekly workout and recovery splits.
6. **Fitness FAQ** — Answers common gym questions (warm-ups, soreness, cardio order, progressive overload).
7. **User Profile** — Collects name, age, fitness goal, and experience level in the sidebar to personalize answers.

## How to Run

1. Open PowerShell and navigate to the project directory:
   ```powershell
   cd "C:\Users\Spandana T L\.gemini\antigravity\scratch\fitbot_ai"
   ```
2. Install Flask (if not already installed):
   ```powershell
   pip install -r requirements.txt
   ```
3. Start the Flask server:
   ```powershell
   python app.py
   ```
4. Open your browser and go to:
   ```text
   http://127.0.0.1:5000
   ```

## Optional AI API Integration (No Paid API Required)

FitBot AI runs completely offline out-of-the-box using its built-in rule-based engine (`Built-In FitBot Engine (Offline)`). To connect an OpenAI-compatible AI API later, set `FITBOT_AI_API_KEY` (and optionally `FITBOT_AI_API_URL` and `FITBOT_AI_MODEL`) before running `python app.py`.

## Run Automated Tests

```powershell
python -m unittest discover -s tests -v
```
