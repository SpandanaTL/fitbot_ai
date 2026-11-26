"""Structured gym, exercise, nutrition, weight management, schedule, and FAQ data for FitBot AI."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

FITNESS_GOALS = ["Muscle Gain", "Weight Loss", "Strength", "General Fitness"]
EXPERIENCE_LEVELS = ["Beginner", "Intermediate", "Advanced"]

HEALTH_DISCLAIMER = (
    "Note: FitBot AI provides general fitness and nutrition education, not medical advice. "
    "Consult a physician or certified professional if you have injuries or medical conditions."
)

EXERCISES: List[Dict[str, Any]] = [
    {
        "id": "squat",
        "name": "Goblet / Barbell Squat",
        "muscle_group": "Legs (Quads, Glutes, Core)",
        "level": "Beginner",
        "sets_reps": "3-4 sets x 8-12 reps | Rest: 90 sec",
        "technique": [
            "Stand with feet shoulder-width apart and toes angled slightly outward.",
            "Brace your core, keep your chest proud, and sit your hips back and down.",
            "Keep knees tracking over toes and heels flat on the floor.",
            "Drive through mid-foot to stand back up smoothly.",
        ],
    },
    {
        "id": "bench_press",
        "name": "Dumbbell / Barbell Bench Press",
        "muscle_group": "Chest, Triceps, Front Shoulders",
        "level": "Intermediate",
        "sets_reps": "3-4 sets x 8-12 reps | Rest: 90 sec",
        "technique": [
            "Lie flat with feet planted on the floor and shoulder blades gently pulled back.",
            "Lower the weights smoothly toward mid-chest with elbows at roughly a 45-degree angle.",
            "Press upward in a steady controlled path without bouncing off the chest.",
        ],
    },
    {
        "id": "push_up",
        "name": "Push-Ups (Floor or Incline)",
        "muscle_group": "Chest, Shoulders, Triceps, Core",
        "level": "Beginner",
        "sets_reps": "3 sets x 8-15 reps | Rest: 60 sec",
        "technique": [
            "Place hands slightly wider than shoulders and keep a straight line from head to heels.",
            "Lower your chest toward the floor or bench while keeping your core braced.",
            "Press through your palms to return to the top without letting hips sag.",
        ],
    },
    {
        "id": "lat_pulldown",
        "name": "Lat Pulldown",
        "muscle_group": "Back (Lats), Biceps, Rear Shoulders",
        "level": "Beginner",
        "sets_reps": "3 sets x 10-12 reps | Rest: 60-90 sec",
        "technique": [
            "Grip the bar slightly wider than shoulder-width and sit tall under the thigh pads.",
            "Pull your shoulder blades down and back as you draw the bar to your upper chest.",
            "Control the bar slowly back up until arms are extended without swinging your torso.",
        ],
    },
    {
        "id": "dumbbell_row",
        "name": "One-Arm Dumbbell Row",
        "muscle_group": "Upper & Mid Back, Lats, Biceps",
        "level": "Beginner",
        "sets_reps": "3 sets x 10-12 reps/side | Rest: 60-90 sec",
        "technique": [
            "Support one knee and hand on a flat bench with your spine neutral.",
            "Pull the dumbbell toward your hip by driving your elbow back.",
            "Lower under control to a gentle stretch without twisting your lower back.",
        ],
    },
    {
        "id": "romanian_deadlift",
        "name": "Romanian Deadlift (RDL)",
        "muscle_group": "Hamstrings, Glutes, Lower Back",
        "level": "Intermediate",
        "sets_reps": "3 sets x 8-12 reps | Rest: 90 sec",
        "technique": [
            "Hold dumbbells or a barbell in front of your thighs with a slight knee bend.",
            "Push your hips straight back while sliding the weight down close to your legs.",
            "Stop when you feel a clear hamstring stretch (mid-shin) and drive hips forward to stand.",
        ],
    },
    {
        "id": "shoulder_press",
        "name": "Seated Dumbbell Shoulder Press",
        "muscle_group": "Shoulders (Deltoids), Triceps",
        "level": "Beginner",
        "sets_reps": "3 sets x 8-12 reps | Rest: 60-90 sec",
        "technique": [
            "Sit upright with back supported and dumbbells at shoulder level.",
            "Brace your core and press overhead without shrugging your shoulders.",
            "Lower smoothly back to ear/shoulder level.",
        ],
    },
    {
        "id": "bicep_tricep",
        "name": "Dumbbell Curls & Rope Tricep Pushdowns",
        "muscle_group": "Arms (Biceps & Triceps)",
        "level": "Beginner",
        "sets_reps": "3 sets x 10-15 reps | Rest: 45-60 sec",
        "technique": [
            "Keep elbows tucked still near your ribs so your upper arms do not swing.",
            "Move through a full, controlled range of motion on every repetition.",
        ],
    },
    {
        "id": "plank",
        "name": "Forearm Plank & Dead Bug",
        "muscle_group": "Core (Abs, Obliques, Lower Back Stability)",
        "level": "Beginner",
        "sets_reps": "3 sets x 30-45 sec | Rest: 45 sec",
        "technique": [
            "Keep elbows under shoulders, squeeze glutes, and brace your abs.",
            "Breathe steadily and stop the set if your lower back starts to arch.",
        ],
    },
]

WEEKLY_SCHEDULES: Dict[str, List[Dict[str, str]]] = {
    "Beginner": [
        {"day": "Monday", "plan": "Full Body A (Squats, Push-Ups, Lat Pulldown, Plank)"},
        {"day": "Tuesday", "plan": "Active Recovery (25-30 min brisk walk + mobility)"},
        {"day": "Wednesday", "plan": "Full Body B (RDLs, Shoulder Press, Dumbbell Row, Core)"},
        {"day": "Thursday", "plan": "Rest & Light Stretching"},
        {"day": "Friday", "plan": "Full Body C (Goblet Squats, Incline Press, Pulldown, Arms)"},
        {"day": "Saturday", "plan": "Low-Impact Cardio (25-30 min cycling or incline walk)"},
        {"day": "Sunday", "plan": "Complete Rest & Recovery"},
    ],
    "Intermediate": [
        {"day": "Monday", "plan": "Upper Body Strength (Bench Press, Rows, Shoulder Press, Arms)"},
        {"day": "Tuesday", "plan": "Lower Body & Core (Squats, RDLs, Lunges, Plank)"},
        {"day": "Wednesday", "plan": "Zone-2 Cardio (30 min) + Mobility"},
        {"day": "Thursday", "plan": "Upper Body Hypertrophy (Incline Press, Pulldowns, Lateral Raises)"},
        {"day": "Friday", "plan": "Lower Body Posterior & Core (RDLs, Leg Press, Dead Bug)"},
        {"day": "Saturday", "plan": "Light Conditioning / Brisk Walk (25 min)"},
        {"day": "Sunday", "plan": "Rest & Sleep Priority"},
    ],
    "Advanced": [
        {"day": "Monday", "plan": "Push (Bench Press, Overhead Press, Cable Fly, Triceps)"},
        {"day": "Tuesday", "plan": "Pull (Barbell Rows, Lat Pulldown, Rear Delts, Biceps)"},
        {"day": "Wednesday", "plan": "Legs & Core (Back Squats, RDLs, Walking Lunges, Plank)"},
        {"day": "Thursday", "plan": "Active Recovery & 30 min Steady Cardio"},
        {"day": "Friday", "plan": "Upper Body Volume (Presses, Rows, Shoulders, Arms)"},
        {"day": "Saturday", "plan": "Lower Body & Conditioning Finisher"},
        {"day": "Sunday", "plan": "Complete Rest"},
    ],
}

NUTRITION_TIPS: List[str] = [
    "Build balanced plates: ~1/2 vegetables or fruit, ~1/4 quality protein, ~1/4 whole-grain carbohydrates, plus a small portion of healthy fats.",
    "Include protein in every main meal (eggs, chicken, fish, Greek yogurt, paneer, tofu, lentils, chickpeas, or soy).",
    "Choose slow-digesting carbs around workouts (oats, brown/white rice, whole-wheat roti, sweet potatoes, bananas) for steady energy.",
    "Stay hydrated throughout the day (~2.5-3.5 liters depending on body size and sweat rate).",
    "Minimize ultra-processed sugary drinks and prioritize whole, minimally processed foods 80-85% of the time.",
]

WEIGHT_MANAGEMENT_GUIDE: Dict[str, List[str]] = {
    "Weight Loss": [
        "Use a gentle, sustainable calorie deficit (~300-450 kcal below maintenance) instead of crash dieting.",
        "Keep protein high at each meal to protect lean muscle and help you stay full longer.",
        "Combine 3-4 weekly strength workouts with daily walking (7,000-10,000 steps) and 7-9 hours of sleep.",
    ],
    "Muscle Gain": [
        "Eat in a modest calorie surplus (~200-350 kcal above maintenance) focused on nutrient-dense foods.",
        "Train consistently with progressive overload—aim to gradually increase reps or weight with clean form.",
        "Prioritize post-workout protein + carbohydrates and get 7-9 hours of sleep for muscle recovery.",
    ],
}

FITNESS_FAQS: List[Dict[str, str]] = [
    {
        "q": "How long should I warm up before lifting?",
        "a": "Spend 5-10 minutes doing light cardio (brisk walking or cycling), dynamic arm/hip mobility, and 1-2 light warm-up sets of your first exercise.",
    },
    {
        "q": "How many days a week should a beginner go to the gym?",
        "a": "3 days per week (for example Mon/Wed/Fri) of full-body strength training gives great results while allowing recovery days in between.",
    },
    {
        "q": "Why am I sore after workouts (DOMS)?",
        "a": "Delayed Onset Muscle Soreness (DOMS) is normal when starting or trying new exercises. Gentle walking, hydration, protein, and sleep help—sharp joint pain is NOT normal, so stop if you feel sharp pain.",
    },
    {
        "q": "Should I do cardio before or after weights?",
        "a": "If your priority is strength or muscle building, lift weights first while fresh and do cardio afterward (or on separate days).",
    },
    {
        "q": "What is progressive overload?",
        "a": "Gradually increasing training challenge over weeks—by adding 1-2 reps, adding small weight increments, or improving control and form.",
    },
]


def build_workout_plan(goal: str = "General Fitness", experience: str = "Beginner", age: int = 25) -> Dict[str, Any]:
    """Generate a personalized workout plan based on fitness goal, experience level, and age."""
    level = experience if experience in EXPERIENCE_LEVELS else "Beginner"
    target_goal = goal if goal in FITNESS_GOALS else "General Fitness"

    if level == "Beginner":
        selected_ids = ["squat", "push_up", "lat_pulldown", "shoulder_press", "plank"]
    elif level == "Intermediate":
        selected_ids = ["bench_press", "dumbbell_row", "squat", "romanian_deadlift", "bicep_tricep"]
    else:
        selected_ids = ["bench_press", "dumbbell_row", "squat", "romanian_deadlift", "shoulder_press", "plank"]

    by_id = {e["id"]: e for e in EXERCISES}
    exercises = [by_id[eid] for eid in selected_ids if eid in by_id]

    age_note = (
        "Extra focus on joint warm-ups and controlled tempo is especially helpful for recovery."
        if age >= 40
        else "Focus on mastering clean technique before chasing heavier weights."
    )

    goal_notes = {
        "Weight Loss": "Keep rest periods brisk (45-60 sec) and add 15-20 min incline walking or cycling after lifting.",
        "Muscle Gain": "Rest 60-90 sec between sets and aim to add a rep or small weight bump each week.",
        "Strength": "Rest 90-120 sec on main compound lifts and focus on crisp, powerful reps.",
        "General Fitness": "Maintain balanced effort across strength, core stability, and light cardio.",
    }

    return {
        "title": f"{level} {target_goal} Workout Plan",
        "schedule": WEEKLY_SCHEDULES[level][0]["plan"].split("(")[0].strip() + f" ({level})",
        "warmup": "5-8 min light cardio + dynamic shoulder & hip circles",
        "exercises": exercises,
        "goal_tip": goal_notes[target_goal],
        "age_note": age_note,
    }


def search_exercise(query: str) -> Optional[Dict[str, Any]]:
    """Find a matching exercise by name or muscle keyword."""
    q = query.lower()
    alias_map = {
        "squat": "squat",
        "leg": "squat",
        "bench": "bench_press",
        "chest": "bench_press",
        "pushup": "push_up",
        "push-up": "push_up",
        "push up": "push_up",
        "pulldown": "lat_pulldown",
        "lat": "lat_pulldown",
        "row": "dumbbell_row",
        "back": "dumbbell_row",
        "deadlift": "romanian_deadlift",
        "rdl": "romanian_deadlift",
        "hamstring": "romanian_deadlift",
        "shoulder": "shoulder_press",
        "press": "shoulder_press",
        "arm": "bicep_tricep",
        "bicep": "bicep_tricep",
        "tricep": "bicep_tricep",
        "curl": "bicep_tricep",
        "plank": "plank",
        "core": "plank",
        "abs": "plank",
    }
    for key, ex_id in alias_map.items():
        if key in q:
            for ex in EXERCISES:
                if ex["id"] == ex_id:
                    return ex
    return None
