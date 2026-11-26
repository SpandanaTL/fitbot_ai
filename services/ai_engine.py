"""AI engine for FitBot AI: rule-based gym assistant with optional external AI API hook."""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from typing import Any, Dict, Optional, Tuple

from services.fitness_data import (
    EXERCISES,
    FITNESS_FAQS,
    HEALTH_DISCLAIMER,
    NUTRITION_TIPS,
    WEEKLY_SCHEDULES,
    WEIGHT_MANAGEMENT_GUIDE,
    build_workout_plan,
    search_exercise,
)


def get_ai_status() -> Dict[str, Any]:
    """Return active AI mode without requiring any paid API."""
    api_key = os.environ.get("FITBOT_AI_API_KEY", "").strip()
    model = os.environ.get("FITBOT_AI_MODEL", "gpt-4o-mini").strip()
    api_url = os.environ.get("FITBOT_AI_API_URL", "https://api.openai.com/v1/chat/completions").strip()
    enabled = bool(api_key)
    return {
        "external_ai_enabled": enabled,
        "mode": "external_ai" if enabled else "built_in",
        "mode_label": f"External AI ({model})" if enabled else "Built-In FitBot Engine (Offline)",
        "model": model if enabled else None,
        "api_url": api_url if enabled else None,
    }


def _call_external_ai(message: str, profile: Dict[str, Any], status: Dict[str, Any]) -> Optional[str]:
    """Optional OpenAI-compatible API call when user explicitly configures FITBOT_AI_API_KEY."""
    api_key = os.environ.get("FITBOT_AI_API_KEY", "").strip()
    if not api_key:
        return None

    system_prompt = (
        "You are FitBot AI, a professional gym and fitness assistant. "
        "Help with workout planning, exercise techniques, weekly schedules, general nutrition, "
        "weight management, and gym FAQs. Never diagnose medical conditions or recommend extreme diets. "
        f"Member profile: Age {profile['age']}, Goal: {profile['goal']}, Experience: {profile['experience']}."
    )
    payload = {
        "model": status["model"],
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": message},
        ],
        "temperature": 0.6,
        "max_tokens": 450,
    }
    req = urllib.request.Request(
        status["api_url"],
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            choices = body.get("choices") or []
            if choices and "message" in choices[0]:
                return choices[0]["message"].get("content", "").strip() or None
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError):
        return None
    return None


def _format_workout_plan_text(goal: str, experience: str, age: int) -> str:
    plan = build_workout_plan(goal=goal, experience=experience, age=age)
    ex_lines = "\n".join(
        f"  {i + 1}. **{e['name']}** ({e['muscle_group']}) — {e['sets_reps']}"
        for i, e in enumerate(plan["exercises"])
    )
    return (
        f"**{plan['title']}** (Age {age})\n"
        f"- **Warm-Up:** {plan['warmup']}\n"
        f"- **Exercises:**\n{ex_lines}\n"
        f"- **Goal Focus:** {plan['goal_tip']}\n"
        f"- **Coaching Note:** {plan['age_note']}"
    )


def _format_weekly_schedule_text(goal: str, experience: str) -> str:
    days = WEEKLY_SCHEDULES.get(experience, WEEKLY_SCHEDULES["Beginner"])
    day_lines = "\n".join(f"- **{d['day']}:** {d['plan']}" for d in days)
    return (
        f"**7-Day Weekly Workout Schedule ({experience} | {goal})**\n\n"
        f"{day_lines}\n\n"
        "*Tip: Stay hydrated and prioritize 7-9 hours of sleep on recovery days.*"
    )


def generate_fitbot_reply(user_message: str, profile: Optional[Dict[str, Any]] = None) -> Tuple[str, str]:
    """Generate a personalized FitBot AI reply; uses optional external API only if configured."""
    status = get_ai_status()
    prof = profile or {"name": "Member", "age": 25, "goal": "General Fitness", "experience": "Beginner"}
    goal = prof.get("goal", "General Fitness")
    experience = prof.get("experience", "Beginner")
    age = int(prof.get("age", 25))
    name = prof.get("name", "").strip()
    greet_name = f"{name}, " if name and name.lower() != "member" else ""

    if status["external_ai_enabled"]:
        ext_reply = _call_external_ai(user_message, prof, status)
        if ext_reply:
            return ext_reply, "external_ai"

    text = user_message.strip().lower()
    if not text:
        return "Please type a fitness, workout, exercise, nutrition, or schedule question.", "built_in"

    # Safety guardrails
    if any(w in text for w in ["steroid", "anabolic", "tren", "dianabol", "dbol", "sarm"]):
        return (
            "Anabolic steroids carry serious health risks including heart strain, liver damage, "
            "and hormonal suppression. FitBot AI does not provide steroid cycles or dosages—stick to "
            "safe, natural training, nutrition, and recovery.",
            "built_in",
        )

    if any(w in text for w in ["crash diet", "starve", "500 cal", "diagnose", "injury", "chest pain"]):
        return (
            f"{greet_name}I provide general gym and fitness education—not medical diagnoses or extreme diets. "
            f"{HEALTH_DISCLAIMER}",
            "built_in",
        )

    # Greetings & conversational niceties
    if re.search(r"\b(hi|hello|hey|hii|good morning|good afternoon|good evening|namaste)\b", text) and len(text.split()) <= 5:
        return (
            f"Hello {name or 'there'}! I am **FitBot AI** (Profile: {experience} | Goal: {goal} | Age: {age}).\n\n"
            "How can I help with your training today? Try asking for a **workout plan**, "
            "**exercise technique**, **weekly schedule**, **nutrition tips**, **weight management**, or **fitness FAQs**.",
            "built_in",
        )

    if any(w in text for w in ["thank", "thanks", "awesome", "great"]):
        return "You're welcome! Stay consistent with your workouts and let me know whenever you need another plan or exercise tip.", "built_in"

    # 5. Weekly Workout Schedule
    if any(w in text for w in ["weekly", "week", "7-day", "7 day", "schedule", "split"]):
        req_level = experience
        for lvl in ["Beginner", "Intermediate", "Advanced"]:
            if lvl.lower() in text:
                req_level = lvl
        return _format_weekly_schedule_text(goal, req_level), "built_in"

    # 6. Fitness FAQ
    if any(w in text for w in ["faq", "warm up", "warm-up", "sore", "doms", "cardio", "progressive overload", "how many days"]):
        stop_words = {"after", "before", "should", "could", "would", "about", "there"}
        best_item = None
        best_score = 0
        for item in FITNESS_FAQS:
            q_words = [
                w.strip("?.,()")
                for w in item["q"].lower().split()
                if len(w.strip("?.,()")) >= 4 and w.strip("?.,()") not in stop_words
            ]
            score = sum(1 for w in q_words if w in text)
            if score > best_score:
                best_score = score
                best_item = item
        if best_item and best_score > 0:
            return f"**{best_item['q']}**\n{best_item['a']}", "built_in"
        faq_lines = "\n\n".join(f"**Q: {f['q']}**\n{f['a']}" for f in FITNESS_FAQS)
        return f"**Frequently Asked Gym Questions**\n\n{faq_lines}", "built_in"

    # 2. Exercise Guide (specific exercise or general guide)
    matched_ex = search_exercise(text)
    if matched_ex and ("exercise" in text or "how to" in text or "technique" in text or "form" in text or "muscle" in text or "guide" in text or any(k in text for k in ["squat", "bench", "push", "pulldown", "row", "deadlift", "shoulder", "curl", "tricep", "plank"])):
        steps = "\n".join(f"  {i + 1}. {step}" for i, step in enumerate(matched_ex["technique"]))
        return (
            f"**{matched_ex['name']}** ({matched_ex['level']})\n"
            f"- **Target Muscle Group:** {matched_ex['muscle_group']}\n"
            f"- **Sets & Reps:** {matched_ex['sets_reps']}\n"
            f"- **Technique:**\n{steps}",
            "built_in",
        )

    if "exercise guide" in text or ("exercise" in text and "list" in text) or "muscle group" in text:
        ex_list = "\n".join(
            f"- **{e['name']}** — Target: {e['muscle_group']} ({e['sets_reps']})"
            for e in EXERCISES
        )
        return f"**Exercise Guide & Target Muscle Groups**\n\n{ex_list}\n\n*Ask about any exercise (e.g., 'How to do squats?') for step-by-step technique.*", "built_in"

    # 4. Weight Management
    if any(w in text for w in ["weight management", "weight loss", "lose weight", "fat loss", "muscle gain", "gain weight", "bulk"]):
        loss_lines = "\n".join(f"- {tip}" for tip in WEIGHT_MANAGEMENT_GUIDE["Weight Loss"])
        gain_lines = "\n".join(f"- {tip}" for tip in WEIGHT_MANAGEMENT_GUIDE["Muscle Gain"])
        asks_loss = any(w in text for w in ["weight loss", "lose weight", "fat loss"])
        asks_gain = any(w in text for w in ["muscle gain", "gain weight", "bulk"])

        if asks_loss and not asks_gain and "weight management" not in text:
            return f"**Weight Loss Guidance**\n{loss_lines}\n\n*{HEALTH_DISCLAIMER}*", "built_in"
        if asks_gain and not asks_loss and "weight management" not in text:
            return f"**Muscle Gain Guidance**\n{gain_lines}\n\n*{HEALTH_DISCLAIMER}*", "built_in"
        return (
            f"**Weight Management Guidance**\n\n"
            f"**For Weight Loss:**\n{loss_lines}\n\n"
            f"**For Muscle Gain:**\n{gain_lines}\n\n*{HEALTH_DISCLAIMER}*",
            "built_in",
        )

    # 3. Nutrition Assistant
    if any(w in text for w in ["nutrition", "food", "eat", "meal", "diet", "protein", "healthy eating"]):
        tips = "\n".join(f"- {tip}" for tip in NUTRITION_TIPS)
        return f"**Nutrition Assistant – Healthy Eating Suggestions**\n\n{tips}\n\n*{HEALTH_DISCLAIMER}*", "built_in"

    # 1. Workout Planner
    if any(w in text for w in ["workout", "routine", "plan", "gym", "train", "strength", "beginner", "intermediate", "advanced"]):
        req_level = experience
        for lvl in ["Beginner", "Intermediate", "Advanced"]:
            if lvl.lower() in text:
                req_level = lvl
        req_goal = goal
        for g in ["Muscle Gain", "Weight Loss", "Strength", "General Fitness"]:
            if g.lower() in text:
                req_goal = g
        return _format_workout_plan_text(req_goal, req_level, age), "built_in"

    # Unknown question fallback
    return (
        "I am **FitBot AI**, focused on gym training and nutrition support. Try asking me about:\n"
        "- **Workout Planner:** *'Generate my workout plan'*\n"
        "- **Exercise Guide:** *'How to do squats with proper technique?'*\n"
        "- **Nutrition Assistant:** *'Give me healthy eating suggestions'*\n"
        "- **Weight Management:** *'Tips for weight loss and muscle gain'*\n"
        "- **Weekly Schedule:** *'Create my 7-day weekly workout schedule'*\n"
        "- **Fitness FAQ:** *'Show common gym FAQs'*",
        "built_in",
    )
