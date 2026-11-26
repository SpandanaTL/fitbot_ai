"""Automated test suite for FitBot AI – Smart Gym Assistant Chatbot."""

import os
import unittest

from app import SESSION_STORE, app


class FitBotAITestCase(unittest.TestCase):
    def setUp(self) -> None:
        os.environ.pop("FITBOT_AI_API_KEY", None)
        SESSION_STORE.clear()
        self.client = app.test_client()

    def test_index_welcome_screen_and_static_assets(self) -> None:
        home = self.client.get("/")
        self.assertEqual(home.status_code, 200)
        self.assertIn(b"Welcome to FitBot", home.data)
        self.assertIn(b"Workout Planner", home.data)
        self.assertIn(b"Exercise Guide", home.data)
        self.assertIn(b"Nutrition Assistant", home.data)
        self.assertIn(b"Weight Management", home.data)
        self.assertIn(b"Weekly Schedule", home.data)
        self.assertIn(b"Fitness FAQ", home.data)
        home.close()

        css = self.client.get("/static/css/style.css")
        self.assertEqual(css.status_code, 200)
        css.close()

        js = self.client.get("/static/js/app.js")
        self.assertEqual(js.status_code, 200)
        js.close()

    def test_user_profile_and_personalized_workout(self) -> None:
        bad = self.client.post("/api/profile", json={"age": 5, "goal": "Muscle Gain", "experience": "Beginner"})
        self.assertEqual(bad.status_code, 400)

        saved = self.client.post(
            "/api/profile",
            json={"name": "Sam", "age": 29, "goal": "Muscle Gain", "experience": "Intermediate"},
        )
        self.assertEqual(saved.status_code, 200)
        self.assertEqual(saved.get_json()["profile"]["goal"], "Muscle Gain")

        plan_res = self.client.post("/api/chat", json={"message": "Generate my personalized workout plan"})
        self.assertEqual(plan_res.status_code, 200)
        reply = plan_res.get_json()["reply"]
        self.assertIn("Intermediate Muscle Gain Workout Plan", reply)
        self.assertIn("Age 29", reply)

    def test_all_gym_features_and_session_history(self) -> None:
        ex = self.client.post("/api/chat", json={"message": "How do I do squats with proper technique?"})
        self.assertEqual(ex.status_code, 200)
        self.assertIn("Target Muscle Group", ex.get_json()["reply"])

        nut = self.client.post("/api/chat", json={"message": "Give me healthy eating suggestions"})
        self.assertEqual(nut.status_code, 200)
        self.assertIn("Nutrition Assistant", nut.get_json()["reply"])

        wm = self.client.post("/api/chat", json={"message": "Give me weight loss and muscle gain guidance"})
        self.assertEqual(wm.status_code, 200)
        self.assertIn("Weight Management", wm.get_json()["reply"])

        wk = self.client.post("/api/chat", json={"message": "Create my 7-day weekly workout schedule"})
        self.assertEqual(wk.status_code, 200)
        self.assertIn("Monday", wk.get_json()["reply"])
        self.assertIn("Sunday", wk.get_json()["reply"])

        faq = self.client.post("/api/chat", json={"message": "Can I do cardio after weights?"})
        self.assertEqual(faq.status_code, 200)
        self.assertIn("cardio", faq.get_json()["reply"].lower())

        # Verify API data endpoints
        self.assertEqual(self.client.get("/api/workout-plan").status_code, 200)
        self.assertEqual(self.client.get("/api/weekly-schedule").status_code, 200)
        self.assertEqual(self.client.get("/api/exercises").status_code, 200)
        self.assertEqual(self.client.get("/api/faq").status_code, 200)

        # Verify session history persists on refresh and resets on /api/clear
        home_hist = self.client.get("/")
        self.assertIn(b"Can I do cardio after weights?", home_hist.data)
        home_hist.close()

        self.assertEqual(self.client.post("/api/clear").status_code, 200)
        home_clean = self.client.get("/")
        self.assertNotIn(b"Can I do cardio after weights?", home_clean.data)
        home_clean.close()


if __name__ == "__main__":
    unittest.main()
