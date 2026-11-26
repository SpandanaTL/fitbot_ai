"""Flask backend for FitBot AI – Professional Gym Assistant Chatbot."""

from __future__ import annotations

import os
import uuid
from typing import Any, Dict

from flask import Flask, jsonify, render_template, request, session

from services.ai_engine import generate_fitbot_reply, get_ai_status
from services.fitness_data import (
    EXERCISES,
    EXPERIENCE_LEVELS,
    FITNESS_FAQS,
    FITNESS_GOALS,
    WEEKLY_SCHEDULES,
    build_workout_plan,
)

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "fitbot-ai-gym-assistant-key")

# In-memory session store keyed by cookie session ID (no external DB or paid API required)
SESSION_STORE: Dict[str, Dict[str, Any]] = {}


def get_session_state() -> Dict[str, Any]:
    """Get or initialize the member's session state (chat history + user profile)."""
    sid = session.get("sid")
    if not sid or sid not in SESSION_STORE:
        sid = uuid.uuid4().hex
        session["sid"] = sid
        SESSION_STORE[sid] = {
            "history": [],
            "profile": {
                "name": "Member",
                "age": 25,
                "goal": "General Fitness",
                "experience": "Beginner",
            },
        }
    return SESSION_STORE[sid]


@app.route("/")
def index():
    """Render the ChatGPT-style FitBot AI interface."""
    state = get_session_state()
    return render_template(
        "index.html",
        profile=state["profile"],
        chat_history=state["history"],
        ai_status=get_ai_status(),
        goals=FITNESS_GOALS,
        levels=EXPERIENCE_LEVELS,
    )


@app.route("/api/profile", methods=["GET", "POST"])
def user_profile():
    """Get or update the member's fitness profile (goal, age, experience level)."""
    state = get_session_state()
    if request.method == "GET":
        return jsonify({"profile": state["profile"]})

    data = request.get_json(silent=True) or {}
    name = str(data.get("name", state["profile"]["name"])).strip() or "Member"
    goal = data.get("goal", state["profile"]["goal"])
    experience = data.get("experience", state["profile"]["experience"])

    try:
        age = int(data.get("age", state["profile"]["age"]))
    except (TypeError, ValueError):
        return jsonify({"error": "Age must be a whole number."}), 400

    if not (13 <= age <= 100):
        return jsonify({"error": "Age must be between 13 and 100."}), 400
    if goal not in FITNESS_GOALS:
        return jsonify({"error": f"Goal must be one of: {', '.join(FITNESS_GOALS)}"}), 400
    if experience not in EXPERIENCE_LEVELS:
        return jsonify({"error": f"Experience level must be one of: {', '.join(EXPERIENCE_LEVELS)}"}), 400

    state["profile"] = {
        "name": name[:50],
        "age": age,
        "goal": goal,
        "experience": experience,
    }
    return jsonify({"profile": state["profile"]})


@app.route("/api/workout-plan", methods=["GET"])
def workout_plan():
    """Return a structured workout plan based on the member's profile."""
    state = get_session_state()
    prof = state["profile"]
    goal = request.args.get("goal", prof["goal"])
    experience = request.args.get("experience", prof["experience"])
    age = request.args.get("age", prof["age"], type=int)
    return jsonify({"plan": build_workout_plan(goal=goal, experience=experience, age=age)})


@app.route("/api/weekly-schedule", methods=["GET"])
def weekly_schedule():
    """Return a 7-day weekly workout schedule for the member's experience level."""
    state = get_session_state()
    level = request.args.get("experience", state["profile"]["experience"])
    if level not in EXPERIENCE_LEVELS:
        level = "Beginner"
    return jsonify({"experience": level, "schedule": WEEKLY_SCHEDULES[level]})


@app.route("/api/exercises", methods=["GET"])
def exercises():
    """Return the exercise guide list."""
    return jsonify({"exercises": EXERCISES})


@app.route("/api/faq", methods=["GET"])
def faq():
    """Return common fitness FAQs."""
    return jsonify({"faqs": FITNESS_FAQS})


@app.route("/api/chat", methods=["POST"])
def chat():
    """Handle ChatGPT-style conversation messages and persist session history."""
    state = get_session_state()
    data = request.get_json(silent=True) or {}
    user_message = str(data.get("message", "")).strip()

    if not user_message:
        return jsonify({"error": "Please enter a message."}), 400

    reply, mode = generate_fitbot_reply(user_message, profile=state["profile"])
    state["history"].append({"sender": "user", "text": user_message, "mode": "user"})
    state["history"].append({"sender": "bot", "text": reply, "mode": mode})
    if len(state["history"]) > 60:
        state["history"] = state["history"][-60:]

    return jsonify({
        "reply": reply,
        "mode": mode,
        "profile": state["profile"],
    })


@app.route("/api/clear", methods=["POST"])
def clear_chat():
    """Clear current session chat history and restore the welcome screen."""
    state = get_session_state()
    state["history"] = []
    return jsonify({"status": "cleared"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="127.0.0.1", port=port, debug=True)
