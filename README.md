<div align="center">

# 🤖 Agentic AI Code Reviewer

### *Your code has bugs. Let the agent find them — before your users do.*

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![LLM](https://img.shields.io/badge/LLM-Powered-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-Drdhx-181717?style=for-the-badge&logo=github)](https://github.com/Drdhx)

<br>

**Paste your code. The agent thinks. You get a full report.**

No buttons to click. No options to configure. The AI decides what to review — and does it.

</div>

---

## What Is This?

This is not a linter. It's not a static analyzer. It's an **autonomous AI agent** that reads your code, reasons about what kind of review it needs, and then dispatches the right tools to do the job.

You paste code. You click one button. The agent handles the rest.

It decides whether your code needs bug detection, a security audit, a refactor suggestion, unit tests, or all of the above — and it does all of that using coordinated LLM calls under the hood. The result is a full code review report built just for your specific code, not a one-size-fits-all template.

---

## How It Works

![How It Works](how_it_works.svg)

Here's the basic loop the agent runs every time you submit code:

**Step 1 — You paste your code.** Python, JavaScript, Java, C++, TypeScript — anything works. The Streamlit UI takes it in.

**Step 2 — The agent wakes up.** The orchestrator in `agent.py` receives the code and starts the reasoning process.

**Step 3 — The agent asks the LLM: "What should I do?"** This is the key difference from a regular app. Instead of blindly running every tool, the agent sends a decision prompt to the LLM asking which tools are actually relevant. For a short utility function, it might decide only bug detection and testing matter. For a web backend with database queries, it'll add a security check. The LLM returns a JSON list of tool names.

**Step 4 — The tools run.** Each chosen tool calls the LLM with a tightly focused prompt — one for bugs, one for security, one for tests, etc. These run sequentially, each with a clean context and no cross-contamination between tools.

**Step 5 — You get a report.** Results are displayed in a card grid in the UI — one card per tool that ran, with an expander so you can read the full output.

The whole thing takes 10–30 seconds depending on how many tools were selected.

---

## How to Use

![How to Use](how_to_use.svg)

### Step 1 — Get your free API key

Open [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey), sign in with any Gmail account, and click **Create API key in new project**. Copy the key. It's free, no credit card needed.

Back in the app, go to the **🔑 API Key Setup** tab, paste the key, and click **Save API Key**. You'll see a green confirmation. Your key is only stored in your browser session — it never leaves your machine.

### Step 2 — Paste your code and run

Switch to the **🧪 Code Reviewer** tab. Paste any code you want reviewed into the text area. Select the language from the dropdown (optional — the agent figures it out anyway). Click **🚀 Run Agent**.

A progress bar will show you what the agent is doing in real time: reading your code, asking the LLM which tools to run, calling each tool, building the report.

### Step 3 — Read your report

The agent report shows up below the button. At the top you'll see which tools the agent chose. Below that, each tool's output is shown in its own card. Click any card to expand and read the full analysis.

### Bonus — Try the live demo first

Go to the **📖 How It Works** tab and click **▶️ Run Agent on Sample Code**. This loads a pre-written Python file with three intentional bugs — a division-by-zero crash, a hardcoded password, and an assignment operator used instead of comparison. Watch the terminal log update in real time, then see the full agent output. A great way to understand what the agent does before running it on your own code.

---

## The 6 Tools

The agent picks from these six tools based on what your code actually needs:

**🐛 detect_bugs** — Scans for logic errors, runtime exceptions, off-by-one issues, and undefined behavior. Gives you the line number, explains what's wrong, and tells you how to fix it.

**🔒 check_security** — Looks for SQL injection vulnerabilities, hardcoded passwords and API keys, unsafe handling of user input, and other common security risks. If nothing is found, it says so clearly.

**✨ suggest_refactor** — Rewrites your code to be cleaner and more idiomatic. Shows you the improved version and explains what changed and why — actual structural improvements, not generic advice.

**📖 explain_code** — Explains what the code does in plain English, step by step. Useful if you inherited someone else's code and need to understand it fast, or if you want to verify the code does what you think it does.

**🧪 generate_tests** — Writes ready-to-run `pytest` unit tests. Covers the normal path, edge cases (empty lists, zero, None), and error cases where exceptions should be raised.

**📊 score_complexity** — Scores the code on three dimensions: readability, maintainability, and performance — each out of 10, with a one-sentence reason per score and an overall grade.

---

## Why This Is an Agent (Not Just a Chatbot)

Most "AI coding tools" are glorified text boxes — you ask a question, you get an answer. That's not an agent. An agent has a **reasoning step** before acting.

| A regular coding tool | This agent |
|---|---|
| You click "Check Bugs" manually | Agent decides whether bug-checking is needed |
| Same steps run every time | Different code gets a different set of tools |
| One AI call per action | Multiple coordinated LLM calls per review |
| No reasoning before acting | Agent reasons first, then dispatches tools |
| You configure what to check | Agent configures itself |

The agent doesn't just answer questions — it **plans**, **decides**, and **acts**. That's the definition of agentic behavior.

---

## Architecture

![Architecture Diagram](architecture.svg)

```
app.py  ──►  agent.py  ──►  tools.py  ──►  LLM API
  UI          Orchestrator     6 tools       AI responses
               (reasons)      (executes)
```

The three files have a clean separation of concerns. `app.py` handles all the UI — it collects code from the user and displays results, and knows nothing about how the AI works. `agent.py` is the brain — it configures the LLM, runs the decision prompt, parses the JSON response, and loops through the chosen tools. `tools.py` is pure execution — six functions, each with a tightly scoped prompt, each returning a string result back to the agent.

---

## Installation

```bash
# Clone the repo
git clone https://github.com/Drdhx/ai-code-reviewer.git
cd ai-code-reviewer

# Install dependencies (just 2 packages)
pip install -r requirements.txt

# Run
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

### Requirements

```
google-generativeai>=0.7.0
streamlit>=1.28.0
```

Python 3.9 or higher. No Docker, no config files, no environment setup beyond the API key.

---

## Project Structure

```
ai-code-reviewer/
│
├── app.py              ← Streamlit UI: 3 tabs, dark theme, progress bars
├── agent.py            ← Orchestrator: LLM decides which tools to use
├── tools.py            ← 6 tool functions with focused prompts
├── requirements.txt    ← 2 dependencies only
│
├── architecture.svg    ← System architecture diagram
├── how_it_works.svg    ← Step-by-step flow diagram
├── how_to_use.svg      ← UI walkthrough diagram
│
├── LICENSE             ← MIT
└── README.md
```

---

## A Few Things Worth Knowing

**The agent sometimes picks all six tools.** For complex or messy code, the LLM tends to want the full suite. For a clean, simple function, it might only pick two or three. This is expected — the agent is adapting to your code.

**If JSON parsing fails, all tools run.** There's a fallback in `agent.py` — if the LLM returns something other than a valid JSON array (rare, but possible), the agent defaults to running everything. You get a complete review either way.

**Results stay in your session.** Switching between tabs doesn't clear the report — it's stored in Streamlit's session state. You can review results while looking at the How It Works tab side by side.

**The key is never saved.** The API key lives only in `st.session_state` — in memory, in your browser tab. Refreshing the page clears it. Nothing is written to disk or sent to any server other than the LLM API itself.

---

## License

MIT — use it, fork it, build on it.

---

<div align="center">

Built by **[Drdhx](https://github.com/Drdhx)**

*Part of a GenAI Engineer Portfolio — exploring what agentic AI looks like in practice.*

⭐ If this was useful, a star goes a long way.

</div>
