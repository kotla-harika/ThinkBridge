import unittest
from thinkbridge.feedback import evaluate_response

class FeedbackTests(unittest.TestCase):
    def test_returns_expected_fields(self):
        result = evaluate_response("The problem is customer churn because the data shows complaints. I would test two options and measure the impact next week.")
        self.assertIn("score", result)
        self.assertIn("feedback", result)
        self.assertIn("suggestion", result)
        self.assertGreaterEqual(result["score"], 0)
        self.assertLessEqual(result["score"], 100)

    def test_short_answer_is_capped(self):
        result = evaluate_response("I would improve the process.")
        self.assertLessEqual(result["score"], 55)

if __name__ == "__main__":
    unittest.main()
