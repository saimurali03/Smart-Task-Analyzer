from django.test import TestCase
from .scoring import compute_scores, CircularDependencyError

class ScoreTests(TestCase):

    def test_scoring(self):
        tasks = [{
            "title": "A",
            "due_date": "2030-01-01",
            "estimated_hours": 2,
            "importance": 5,
            "dependencies": []
        }]
        result = compute_scores(tasks)
        self.assertIn("score", result[0])

    def test_cycle(self):
        tasks = [
            {"title":"A","due_date":"2030-01-01","estimated_hours":2,"importance":5,"dependencies":[1]},
            {"title":"B","due_date":"2030-01-01","estimated_hours":2,"importance":5,"dependencies":[0]},
        ]

        with self.assertRaises(CircularDependencyError):
            compute_scores(tasks)
