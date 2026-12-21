# Start here — your first portfolio project

## 1. Tools and the purpose of each

- ChatGPT Plus: brainstorm, learn concepts, write documentation, prepare interview answers.
- Codex (signed in with your ChatGPT account): read/edit files in the local project, run tests and review changes. Your allowance depends on your plan.
- VS Code: read and edit the code, run commands in the terminal.
- Python: executes the application. No Node.js or npm installation is needed for this project.
- Git: records versions/commits on your laptop.
- GitHub Desktop: visual Git interface for committing and publishing.
- GitHub website: hosts your repository and displays your README to recruiters.

A ChatGPT subscription is not the same as an application API subscription. This project deliberately requires no API key or extra API billing.

## 2. Put the files in the right place

Extract the ZIP on your computer. This is an example:

```text
Documents/
  AI Engineering Projects/  (your existing Git repository)
    .git/                    (do not delete or copy this)
    skillmap-studio/
      app.py
      analyzer.py
      README.md
      START_HERE.md
      web/
      tests/
```

Don't create another Git repository inside the existing one. Don't copy the ZIP itself into the repository. If you plan to give each project its own repository instead, create a separate folder outside the existing Git repository and initialize it in GitHub Desktop.

## 3. Run it and understand it

Follow README.md (python app.py, open localhost, load the sample and analyze).
Then stop the server and run: python -m unittest discover -s tests -v

Start by opening analyzer.py. Find SKILLS, extract_skills, cosine_similarity, and analyze; trace a sample request. Next read app.py and web/app.js.

## 4. Use Codex step by step

Open the existing AI Engineering Projects project in Codex, then send:

> I'm a BCA graduate and a beginner in Python. Locate skillmap-studio in this repo. Explain its folder structure and analyze the flow from browser to Python and back, in beginner-friendly terms. Don't edit files yet.

> Run the existing unit tests. Show me the commands, explain the results and fix any confirmed failures with my approval.

> Teach me to add a new skill and aliases to analyzer.py. Ask me to write a test, then review it. Explain every change.

> Review this repository for accidental personal data, secrets and unclear documentation. Don't publish it. Suggest three small improvements.

> Help me add one small feature of my choice, with a test and a README update. Show the changed files and explain the code.

Review changes before accepting them. Make a few meaningful, understood changes of your own.

## 5. Publish via GitHub Desktop

1. Open GitHub Desktop and select your existing AI Engineering Projects repository.
2. Click **Changes**. New project files should appear. Check the files; make sure no personal data, API keys or ZIP files are included.
3. Enter a commit Summary: "Add SkillMap Studio skill gap analyzer".
4. Click **Commit to master** (or your branch name). Master is a normal branch.
5. Click **Publish repository** if it has never been published. Choose your account, confirm the name, and only uncheck "Keep this code private" if you want the code to be public for recruiters.
6. Click **Publish repository**. For an already-published repository, select **Push origin** instead.
7. Open the repository on GitHub and navigate to skillmap-studio. Check that README, code and tests appear. Copy this real project-folder URL for your resume.
8. For every later improvement: save, test, commit and push.

If there are no local changes, check that you extracted the actual source files into the same folder that GitHub Desktop is tracking. GitHub Desktop never executes the Python app. GitHub hosts the source, not the running local Python server.

## 6. Resume template

**SkillMap Studio | Python, HTML, CSS, JavaScript, NLP fundamentals, Git**

- Implemented and tested a local web application that compares profile text with job descriptions using alias-based skill extraction and cosine similarity.
- Developed a responsive dashboard with skill-gap analysis, practice questions, suggested learning tasks and JSON report export.

Use these bullets only after you have run, understood and made meaningful contributions to the project. If appropriate, say that Codex assisted development. Do not claim a trained ML model, LLM integration, ATS accuracy, deployment or measurable business impact that you did not implement or verify.

GitHub: paste the actual published project URL.

## 7. Interview practice

- Why this project? A fresher needs an understandable way to identify skills missing from a specific job profile.
- How does coverage work? It divides distinct matched recognized job skills by distinct recognized job skills. No job skills detected means N/A.
- What is cosine similarity? It compares directions of term-count vectors. An identical positive vector yields 1; vectors without shared terms yield 0.
- What happens for Java vs JavaScript? Word boundaries prevent "Java" from matching inside "JavaScript".
- Is this generative AI? No. It's a rule-based and traditional NLP/information-retrieval application. Learning and interview suggestions are templates.
- What can't it do? It cannot verify competence, understand all context, or predict whether you will be hired.
- How did you test it? Run the tests, review the sample outputs, add a test of your own, and explain a failure you fixed.

## 8. Seven-day learning plan

Day 1: Extract, run, understand the project and its purpose.
Day 2: Read the Python analysis engine, trace sample inputs and calculate the matching score by hand.
Day 3: Understand the HTTP API and JSON; run and interpret the tests.
Day 4: Read the frontend. Make a UI improvement you understand.
Day 5: Add a skill to the dictionary and write a test. Update README.
Day 6: Commit and publish; add screenshots using only sample data.
Day 7: Practice explaining the architecture, limitations and your own change. Add a verified URL and accurate bullets to your resume.
