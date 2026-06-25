# AI Code Review Agent

A command-line tool that reviews Python code like a senior developer would.
It combines pylint (a static analysis tool) with Groq AI to produce structured, actionable feedback on any Python file.


# What I built and how it works
it works in three stages:

Stage 1 — Static analysis
pylint scans the file and returns real, deterministic output: exact line numbers, error codes, warnings.

Stage 2 — AI reasoning
The code AND the pylint output are sent together to an AI model (Llama 3 via Groq). The AI's job is not to find bugs — pylint already did that. Its job is to explain why each issue matters and what to do about it, like a senior developer would.

Stage 3 — Structured report
Every issue is returned in a fixed format: LINE, SEVERITY, ISSUE, WHY, FIX.


# Project structure

aimc/
├── agent.py       ← the main agent
├── sample.py      ← example buggy file used for testing
├── .env           ← your API key (never share or commit this)
└── README.md      ← this file


Tools, models, and libraries used

ToolPurposepylintStatic analysis — finds style errors, logic issues, unused importsgroqPython library to call the Groq APIllama3-8b-8192The AI model used for reasoning (free via Groq)python-dotenvLoads the API key from a .env file safelysubprocessRuns pylint from inside the Python script


# How to install and run it

1. Install dependencies

bashpip install groq pylint python-dotenv

2. Get a free API key

Go to console.groq.com, create an account, and generate an API key.

3. Create a .env file in the project folder

GROQ_API_KEY=your-key-here

4. Run it on any Python file

bashpython agent.py yourfile.py



# Challenges I ran into

1. API key management
2. Getting structured output
