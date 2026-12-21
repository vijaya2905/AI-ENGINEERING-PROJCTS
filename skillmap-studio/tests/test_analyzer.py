import unittest
from analyzer import analyze, extract_skills, cosine_similarity

class AnalysisTests(unittest.TestCase):
    def test_coverage(self):
        result = analyze("Python and SQL", "Python, SQL and Excel")
        self.assertEqual(result["coverage"], 67)
        self.assertEqual(result["matched"], ["Python", "SQL"])
        self.assertEqual(result["missing"], ["Excel"])
    def test_aliases(self):
        self.assertIn("NLP", extract_skills("Natural language processing"))
        self.assertIn("Power BI", extract_skills("PowerBI"))
    def test_word_boundaries(self):
        self.assertNotIn("Java", extract_skills("JavaScript"))
        self.assertNotIn("Git", extract_skills("GitHub"))
        self.assertIn("C++", extract_skills("C++, C#"))
        self.assertIn("C#", extract_skills("C++, C#"))
    def test_similarity(self):
        self.assertAlmostEqual(cosine_similarity("Python SQL", "Python SQL"), 1)
        self.assertAlmostEqual(cosine_similarity("Python", "Excel"), 0)
        self.assertEqual(cosine_similarity("the", "and"), 0)
    def test_unknown_job(self):
        self.assertIsNone(analyze("Python", "Delivering parcels")["coverage"])
    def test_empty_and_invalid(self):
        for profile, job in [("", "Python"), ("Python", " "), (3, "SQL"), ("x"*25001, "SQL")]:
            with self.subTest(profile_length=len(str(profile))):
                with self.assertRaises(ValueError):
                    analyze(profile, job)
    def test_learning_and_questions(self):
        result = analyze("SQL", "SQL and Excel")
        self.assertEqual(result["learning_tasks"][0]["skill"], "Excel")
        self.assertEqual(len(result["interview_questions"]), 2)

if __name__ == "__main__":
    unittest.main()
