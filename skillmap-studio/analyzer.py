"""Small, transparent natural-language skill matching engine."""
from collections import Counter
from math import sqrt
import re

# An intentionally curated starter vocabulary. Add aliases carefully.
SKILLS = {
    "Python": ["python"], "SQL": ["sql", "structured query language"],
    "Excel": ["excel", "ms excel", "microsoft excel","spreadsheets"],
    "Power BI": ["power bi", "powerbi"], "Tableau": ["tableau"],
    "Statistics": ["statistics", "statistical analysis", "hypothesis testing"],
    "Pandas": ["pandas"], "NumPy": ["numpy"], "Matplotlib": ["matplotlib"],
    "Data Cleaning": ["data cleaning", "data cleansing", "data preprocessing"],
    "Data Visualization": ["data visualization", "data visualisation", "data viz"],
    "Data Analysis": ["data analysis", "data analytics", "exploratory data analysis", "eda"],
    "Machine Learning": ["machine learning", "ml models"],
    "Deep Learning": ["deep learning", "neural networks"],
    "NLP": ["nlp", "natural language processing"],
    "Generative AI": ["generative ai", "genai", "gen ai"],
    "Prompt Engineering": ["prompt engineering", "prompt design"],
    "LLMs": ["llm", "llms", "large language model", "large language models"],
    "Scikit-learn": ["scikit-learn", "scikit learn", "sklearn"],
    "PyTorch": ["pytorch"], "TensorFlow": ["tensorflow"],
    "Git": ["git"], "GitHub": ["github"],
    "REST APIs": ["rest api", "rest apis", "restful api", "restful apis"],
    "HTML": ["html", "html5"], "CSS": ["css", "css3"],
    "JavaScript": ["javascript", "js"], "React": ["react", "reactjs", "react.js"],
    "Node.js": ["node.js", "nodejs", "node js"],
    "Java": ["java"], "C++": ["c++"], "C#": ["c#"],
    "MySQL": ["mysql"], "PostgreSQL": ["postgresql", "postgres"],
    "SQLite": ["sqlite"], "MongoDB": ["mongodb"],
    "Docker": ["docker"], "AWS": ["aws", "amazon web services"],
    "Azure": ["azure"], "Linux": ["linux"],
    "Testing": ["unit testing", "software testing", "pytest", "unittest"],
    "Agile": ["agile", "scrum"],
    "Communication": ["communication skills", "communication"],
    "Problem Solving": ["problem solving", "problem-solving"],
}
TASKS = {
    "Python": "Build a small command-line program that validates user input.",
    "SQL": "Write JOIN, GROUP BY and subquery examples using a sample database.",
    "Excel": "Create a pivot table and chart from a public sample CSV.",
    "Power BI": "Build a dashboard from a public dataset and document its measures.",
    "Data Cleaning": "Clean missing values and duplicates in a sample CSV.",
    "Data Visualization": "Make a bar chart and explain one finding.",
    "Machine Learning": "Train and evaluate a simple classifier on a public dataset.",
    "NLP": "Compare keyword matching and text similarity on sample documents.",
    "Git": "Create a branch, commit a change and merge it.",
    "GitHub": "Publish a repository with a README and one documented change.",
    "REST APIs": "Create a local GET and POST endpoint and test both.",
    "Testing": "Write three unit tests covering normal and invalid inputs.",
    "Generative AI": "Compare responses to three prompts using a small rubric (without sensitive data).",
    "Prompt Engineering": "Design, test and revise three prompts for a realistic task.",
}
STOP = set("a an and are as at be by for from has have i in is it of on or our that the their this to was we will with you your required requirements looking seeking must role job experience candidate skills work working using use strong good knowledge years year ability proficient plus preferred".split())
TOKEN = re.compile(r"[a-z][a-z0-9]*(?:[+#]+|[.-][a-z0-9]+)*", re.I)

def extract_skills(document):
    """Return canonical labels when any exact bounded alias appears."""
    found = []
    for skill, aliases in SKILLS.items():
        if any(re.search(r"(?<![\w+#])" + re.escape(alias) + r"(?![\w+#])", document, re.I) for alias in aliases):
            found.append(skill)
    return found

def counts(document):
    return Counter(t.lower() for t in TOKEN.findall(document) if t.lower() not in STOP)

def cosine_similarity(left, right):
    """Cosine similarity of term-frequency vectors (0 to 1)."""
    a, b = counts(left), counts(right)
    if not a or not b:
        return 0.0
    norm = sqrt(sum(v*v for v in a.values()) * sum(v*v for v in b.values()))
    return sum(a[t] * b[t] for t in a.keys() & b.keys()) / norm

def analyze(profile, job):
    if not isinstance(profile, str) or not isinstance(job, str):
        raise ValueError("Both inputs must be text.")
    if not profile.strip() or not job.strip():
        raise ValueError("Enter both your profile and a job description.")
    if max(len(profile), len(job)) > 25000:
        raise ValueError("Each input must contain at most 25,000 characters.")
    detected = extract_skills(profile)
    requested = extract_skills(job)
    matched = [s for s in requested if s in detected]
    missing = [s for s in requested if s not in detected]
    return {
        "coverage": round(100 * len(matched) / len(requested)) if requested else None,
        "text_similarity": round(100 * cosine_similarity(profile, job)),
        "matched": matched, "missing": missing, "profile_skills": detected,
        "job_skills": requested,
        "learning_tasks": [{"skill": s, "task": TASKS.get(s, f"Build a small hands-on example using {s}, then document what you learned.")} for s in missing],
        "interview_questions": [{"skill": s, "question": f"Explain {s} in your own words. Describe a project or practical example, and one limitation."} for s in requested],
        "note": "Measures mentions in text, not verified proficiency, ATS compatibility or hiring probability. Review negation and job requirements manually."
    }
