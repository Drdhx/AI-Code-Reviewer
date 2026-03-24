import google.generativeai as genai

# ── Each tool sends code to LLM with a focused prompt ──────────────────────
# Tools are simple functions — the agent decides which ones to call

def detect_bugs(code: str, model) -> str:
    """Tool 1: Find bugs in the code"""
    prompt = f"""Analyze this code and find bugs only.
For each bug:
- Line number (if possible)
- What the bug is
- How to fix it

Keep it short and clear.

Code:
{code}"""
    response = model.generate_content(prompt)
    return response.text


def check_security(code: str, model) -> str:
    """Tool 2: Find security vulnerabilities"""
    prompt = f"""Check this code for security issues only.
Look for:
- SQL injection
- Hardcoded passwords/keys
- Unsafe user inputs
- Any other security risks

If none found, say 'No security issues found.'

Code:
{code}"""
    response = model.generate_content(prompt)
    return response.text


def suggest_refactor(code: str, model) -> str:
    """Tool 3: Suggest cleaner, better code"""
    prompt = f"""Refactor this code to make it cleaner and better.
Show the improved code and explain what you changed and why.
Keep explanation simple.

Code:
{code}"""
    response = model.generate_content(prompt)
    return response.text


def explain_code(code: str, model) -> str:
    """Tool 4: Explain what the code does simply"""
    prompt = f"""Explain what this code does in simple English.
- What is the purpose?
- How does it work step by step?
- What does it return or produce?

Explain like teaching a beginner.

Code:
{code}"""
    response = model.generate_content(prompt)
    return response.text


def generate_tests(code: str, model) -> str:
    """Tool 5: Generate pytest unit tests"""
    prompt = f"""Generate pytest unit tests for this code.
- Cover normal cases
- Cover edge cases
- Cover error cases
Write ready-to-run test code.

Code:
{code}"""
    response = model.generate_content(prompt)
    return response.text


def score_complexity(code: str, model) -> str:
    """Tool 6: Score code quality"""
    prompt = f"""Score this code on these 3 things (score out of 10):
1. Readability - how easy to read
2. Maintainability - how easy to update
3. Performance - how efficient

For each score, give one short reason.
End with an overall score out of 10.

Code:
{code}"""
    response = model.generate_content(prompt)
    return response.text


# ── Map tool names to functions ───────────────────────────────────────────────
# Agent uses this dict to call the right tool by name

TOOL_MAP = {
    "detect_bugs": detect_bugs,
    "check_security": check_security,
    "suggest_refactor": suggest_refactor,
    "explain_code": explain_code,
    "generate_tests": generate_tests,
    "score_complexity": score_complexity,
}
