import json
import google.generativeai as genai
from tools import TOOL_MAP

# ── Agent: reads code → decides tools → runs tools → returns results ──────────

def run_agent(code: str, api_key: str) -> dict:
    """
    Main agent function.
    
    Step 1: Setup LLM
    Step 2: Ask LLM which tools to run (decision making)
    Step 3: Run each tool (execution)
    Step 4: Return all results
    """

    # ── Step 1: Setup LLM model ────────────────────────────────────────────
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")

    # ── Step 2: Agent decides which tools to use ──────────────────────────────
    # We tell LLM the available tools and ask it to pick the right ones
    decision_prompt = f"""You are a code review agent. You have these tools available:
- detect_bugs: Find bugs and errors
- check_security: Find security vulnerabilities  
- suggest_refactor: Suggest cleaner code
- explain_code: Explain what the code does
- generate_tests: Generate unit tests
- score_complexity: Score code quality

Analyze this code and decide which tools to run.
Reply with ONLY a JSON array of tool names. Nothing else.
Example: ["detect_bugs", "explain_code"]

Code:
{code}"""

    decision_response = model.generate_content(decision_prompt)
    
    # ── Parse the agent's decision (clean JSON from response) ─────────────────
    raw = decision_response.text.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()
    
    try:
        tools_to_run = json.loads(raw)
    except:
        # If parsing fails, run all tools by default
        tools_to_run = list(TOOL_MAP.keys())

    # ── Step 3: Run each chosen tool ──────────────────────────────────────────
    results = {}
    results["agent_decision"] = tools_to_run  # Save what agent decided

    for tool_name in tools_to_run:
        if tool_name in TOOL_MAP:
            # Call the tool function with the code
            tool_function = TOOL_MAP[tool_name]
            results[tool_name] = tool_function(code, model)

    return results
