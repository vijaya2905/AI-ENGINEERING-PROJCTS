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
        self.assertIn("UI/UX Design", extract_skills("UI/UX designer"))
        self.assertIn("Figma", extract_skills("Figma prototypes"))
        self.assertIn("Frontend Development", extract_skills("front-end development"))
        self.assertIn("Backend Development", extract_skills("backend developer"))
        self.assertIn("Project Management", extract_skills("project management and leadership"))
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
    def test_custom_skills_across_roles(self):
        scenarios = [
            ("UI/UX designer", "Created prototypes in Figma and wrote accessibility guidelines.", "Figma, design systems, accessibility", ["Figma", "Accessibility"], ["Design Systems"]),
            ("Software developer", "Built REST APIs with Python and Docker; used CI/CD pipelines.", "CI/CD, Docker, cloud deployment", ["CI/CD", "Docker"], ["cloud deployment"]),
            ("Data analyst", "Used SQL, Excel and Tableau for dashboards and stakeholder reporting.", "Tableau, stakeholder reporting, dbt", ["Tableau", "stakeholder reporting"], ["dbt"]),
        ]
        for role, profile, custom, matched, missing in scenarios:
            with self.subTest(role=role):
                result = analyze(f"{role}. {profile}", "This role requires practical skills.", custom.split(", "))
                self.assertEqual(result["matched"], matched)
                self.assertEqual(result["missing"], missing)
                self.assertEqual(result["coverage"], round(100 * len(matched) / (len(matched) + len(missing))))
    def test_custom_skill_validation_and_deduplication(self):
        result = analyze("Figma", "Designer role", ["Figma", " figma ", "Design systems"])
        self.assertEqual(result["job_skills"], ["Figma", "Design Systems"])
        with self.assertRaises(ValueError):
            analyze("Figma", "Designer role", "Figma")
        with self.assertRaises(ValueError):
            analyze("Figma", "Designer role", ["x" * 81])

if __name__ == "__main__":
    unittest.main()
