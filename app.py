import streamlit as st
import time
from agent import run_agent

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Code Reviewer",
    page_icon="🤖",
    layout="wide"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .stApp { background-color: #0e1117; color: #e0e0e0; }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: #1a1d27;
        padding: 8px;
        border-radius: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        color: #888;
        border-radius: 8px;
        padding: 8px 20px;
        font-weight: 500;
    }
    .stTabs [aria-selected="true"] {
        background: #7c83fd !important;
        color: white !important;
    }

    /* Result cards */
    .result-card {
        background: #1a1d27;
        border: 1px solid #2d3147;
        border-radius: 10px;
        padding: 18px;
        margin: 8px 0;
    }
    .tool-header {
        font-size: 15px;
        font-weight: bold;
        color: #7c83fd;
        margin-bottom: 8px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    /* Badge pill */
    .badge {
        background: #2d3147;
        color: #7c83fd;
        padding: 3px 12px;
        border-radius: 20px;
        font-size: 12px;
        margin: 3px;
        display: inline-block;
    }

    /* API key box */
    .api-box {
        background: #1a1d27;
        border: 1px solid #2d3147;
        border-radius: 12px;
        padding: 30px;
        margin: 10px 0;
    }

    /* Step card for How It Works */
    .step-card {
        background: #1a1d27;
        border-left: 4px solid #7c83fd;
        border-radius: 8px;
        padding: 16px 20px;
        margin: 10px 0;
    }

    /* Terminal-style demo box */
    .demo-box {
        background: #111318;
        border: 1px solid #2d3147;
        border-radius: 8px;
        padding: 16px;
        font-family: monospace;
        font-size: 13px;
        color: #a8ff78;
        white-space: pre-wrap;
        min-height: 120px;
    }

    /* Green success info */
    .info-green {
        background: #0d2818;
        border: 1px solid #1a5c36;
        border-radius: 8px;
        padding: 14px;
        color: #4ade80;
        margin: 8px 0;
    }
</style>
""", unsafe_allow_html=True)

# ── Session state: keep API key and results across tab switches ───────────────
if "api_key" not in st.session_state:
    st.session_state.api_key = ""
if "results" not in st.session_state:
    st.session_state.results = None

# ── App Title ─────────────────────────────────────────────────────────────────
st.markdown("## 🤖 Agentic AI Code Reviewer")
st.markdown("Powered by LLM · Autonomous Agent · Built for GenAI Engineer Portfolio")
st.divider()

# ── Create 3 tabs ─────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["🔑  API Key Setup", "🧪  Code Reviewer", "📖  How It Works"])


# ════════════════════════════════════════════════════════════════════════════════
# TAB 1 — API KEY SETUP
# ════════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown("### 🔑 Setup Your LLM API Key")
    st.markdown("Your key stays in this browser session only — never saved or sent anywhere else.")

    st.markdown('<div class="api-box">', unsafe_allow_html=True)

    # API key input field
    key_input = st.text_input(
        "Paste LLM API Key",
        value=st.session_state.api_key,
        type="password",
        placeholder="AIzaSy...",
    )

    col_save, col_clear = st.columns([1, 1])
    with col_save:
        if st.button("✅ Save API Key", use_container_width=True, type="primary"):
            if key_input.strip():
                st.session_state.api_key = key_input.strip()
                st.success("✅ Key saved! Switch to the Code Reviewer tab.")
            else:
                st.error("Please paste a valid API key.")
    with col_clear:
        if st.button("🗑️ Clear Key", use_container_width=True):
            st.session_state.api_key = ""
            st.info("Key cleared.")

    st.markdown('</div>', unsafe_allow_html=True)

    # Show current key status
    if st.session_state.api_key:
        st.markdown(
            '<div class="info-green">✅ API Key is active — you can now use the Code Reviewer!</div>',
            unsafe_allow_html=True
        )
    else:
        st.warning("⚠️ No API key saved yet. Follow the steps below.")

    st.divider()

    # Step-by-step instructions to get API key
    st.markdown("### 📋 How to Get a FREE LLM API Key (2 minutes)")

    steps = [
        ("1", "Open Google AI Studio",
         "Go to → **aistudio.google.com/app/apikey**"),
        ("2", "Sign in with Google",
         "Use any Gmail account — completely free, no credit card"),
        ("3", "Click 'Create API Key'",
         "Select **'Create API key in new project'**"),
        ("4", "Copy the key & paste above",
         "Paste it in the field above and click **Save API Key**"),
    ]
    for num, title, desc in steps:
        st.markdown(
            f'<div class="step-card">'
            f'<strong>Step {num} — {title}</strong><br>'
            f'<span style="color:#aaa">{desc}</span>'
            f'</div>',
            unsafe_allow_html=True
        )

    st.markdown("🔗 [Open Google AI Studio →](https://aistudio.google.com/app/apikey)")


# ════════════════════════════════════════════════════════════════════════════════
# TAB 2 — CODE REVIEWER
# ════════════════════════════════════════════════════════════════════════════════
with tab2:

    # Block if no API key
    if not st.session_state.api_key:
        st.warning("⚠️ Please set your API key in the **🔑 API Key Setup** tab first.")
    else:
        st.markdown("### 📝 Paste Your Code")

        code = st.text_area(
            label="code_input",
            placeholder="Paste any code here — Python, JavaScript, Java, C++...",
            height=280,
            label_visibility="collapsed"
        )

        col_lang, col_btn = st.columns([2, 1])
        with col_lang:
            st.selectbox("Language", ["Python", "JavaScript", "Java", "C++", "TypeScript", "Other"])
        with col_btn:
            st.markdown("<br>", unsafe_allow_html=True)
            run_btn = st.button("🚀 Run Agent", use_container_width=True, type="primary")

        st.divider()

        # ── Run Agent with real-time progress ────────────────────────────────
        if run_btn:
            if not code.strip():
                st.warning("⚠️ Please paste some code first.")
            else:
                with st.container():
                    progress_bar = st.progress(0, text="Starting agent...")
                    status = st.empty()

                    status.info("🧠 Step 1/3 — Agent reading your code...")
                    progress_bar.progress(15, text="Reading code...")
                    time.sleep(0.5)

                    status.info("🧠 Step 2/3 — Agent deciding which tools to run...")
                    progress_bar.progress(35, text="Agent deciding tools...")
                    time.sleep(0.5)

                    status.info("⚙️ Step 3/3 — Calling LLM API for each tool...")
                    progress_bar.progress(55, text="Calling LLM...")

                    try:
                        # Real API call happens here
                        results = run_agent(code, st.session_state.api_key)

                        progress_bar.progress(90, text="Building report...")
                        time.sleep(0.3)
                        progress_bar.progress(100, text="✅ Done!")
                        status.success("✅ Agent finished! Full report below.")

                        st.session_state.results = results

                    except Exception as e:
                        status.error(f"❌ Error: {str(e)}")
                        st.info("Double-check your API key in the Setup tab.")

        # ── Show Results ──────────────────────────────────────────────────────
        if st.session_state.results:
            results = st.session_state.results

            st.markdown("### 📊 Agent Report")

            # Show which tools agent chose (auto-decision)
            agent_tools = results.get("agent_decision", [])
            st.markdown(f"**🧠 Agent auto-selected {len(agent_tools)} tools:**")
            badges_html = "".join(
                f'<span class="badge">🔧 {t}</span>' for t in agent_tools
            )
            st.markdown(badges_html, unsafe_allow_html=True)
            st.divider()

            # Tool display labels
            tool_labels = {
                "detect_bugs":      "🐛 Bug Detection",
                "check_security":   "🔒 Security Analysis",
                "suggest_refactor": "✨ Refactored Code",
                "explain_code":     "📖 Code Explanation",
                "generate_tests":   "🧪 Unit Tests",
                "score_complexity": "📊 Complexity Score",
            }

            # Display in 2-column grid
            result_keys = [k for k in results if k != "agent_decision"]
            for i in range(0, len(result_keys), 2):
                cols = st.columns(2)
                for j, col in enumerate(cols):
                    if i + j < len(result_keys):
                        tool_name = result_keys[i + j]
                        label = tool_labels.get(tool_name, tool_name)
                        with col:
                            st.markdown(
                                f'<div class="result-card">'
                                f'<div class="tool-header">{label}</div>'
                                f'</div>',
                                unsafe_allow_html=True
                            )
                            with st.expander(f"View {label}", expanded=True):
                                st.markdown(results[tool_name])


# ════════════════════════════════════════════════════════════════════════════════
# TAB 3 — HOW IT WORKS + LIVE DEMO
# ════════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("### 📖 How the Agent Works — Step by Step")

    # Visual flow diagram as text
    st.code("""
User pastes code
      ↓
🤖 Orchestrator Agent (agent.py)
      → Asks LLM: "What tools should I run?"
      → LLM replies: ["detect_bugs", "check_security", "generate_tests"]
      ↓
🔧 Tool Runner (tools.py)
      → detect_bugs(code)    → LLM finds bugs
      → check_security(code) → LLM checks vulnerabilities
      → generate_tests(code) → LLM writes unit tests
      ↓
📊 Report shown in Streamlit UI (app.py)
    """, language="text")

    st.divider()

    # ── LIVE DEMO ─────────────────────────────────────────────────────────────
    st.markdown("### ▶️ Live Demo — Try on Sample Buggy Code")
    st.markdown("Runs the full agent on a pre-loaded buggy Python file. **Uses your API key.**")

    # Sample code with 3 intentional problems for demo
    sample_code = '''def calculate_average(numbers):
    total = 0
    for num in numbers:
        total = total + num
    average = total / len(numbers)  # Bug: crashes if list is empty!
    return average

def find_user(users, name):
    password = "admin123"           # Security: hardcoded password!
    for user in users:
        if user["name"] = name:     # Bug: = should be ==
            return user
    return None

def process_data(data):
    result = []
    for i in range(len(data)):      # Style: use enumerate() instead
        result.append(data[i] * 2)
    return result
'''

    # Show sample code with syntax highlighting
    with st.expander("👀 View Sample Code (has 3 intentional bugs)", expanded=True):
        st.code(sample_code, language="python")
        st.markdown("""
**3 problems hidden in this code:**
- 🐛 Division by zero when list is empty
- 🔒 Hardcoded password (security risk)
- 🐛 Assignment `=` instead of comparison `==`
        """)

    # Demo run button
    demo_btn = st.button("▶️ Run Agent on Sample Code", type="secondary")

    if demo_btn:
        if not st.session_state.api_key:
            st.warning("⚠️ Set your API key in **🔑 API Key Setup** tab first.")
        else:
            st.markdown("#### 🤖 Real-time Agent Log")

            # Terminal output box — updates step by step
            terminal = st.empty()
            log = ""

            # Simulated real-time log (like a real terminal)
            log_steps = [
                "$ agent.py started\n",
                "$ agent.py started\n[Step 1] Reading code...\n",
                "$ agent.py started\n[Step 1] Reading code...\n[Step 2] Asking LLM: which tools to run?\n",
                "$ agent.py started\n[Step 1] Reading code...\n[Step 2] Asking LLM: which tools to run?\n[Step 3] LLM decided: running selected tools...\n",
                "$ agent.py started\n[Step 1] Reading code...\n[Step 2] Asking LLM: which tools to run?\n[Step 3] LLM decided: running selected tools...\n[Step 4] Calling tools one by one...\n",
                "$ agent.py started\n[Step 1] Reading code...\n[Step 2] Asking LLM: which tools to run?\n[Step 3] LLM decided: running selected tools...\n[Step 4] Calling tools one by one...\n[Step 5] Collecting results...\n",
                "$ agent.py started\n[Step 1] Reading code...\n[Step 2] Asking LLM: which tools to run?\n[Step 3] LLM decided: running selected tools...\n[Step 4] Calling tools one by one...\n[Step 5] Collecting results...\n[Done!]  Report ready ✅\n",
            ]

            for step in log_steps:
                terminal.markdown(
                    f'<div class="demo-box">{step}</div>',
                    unsafe_allow_html=True
                )
                time.sleep(0.5)

            # Run the actual agent
            with st.spinner("Calling LLM API (real request)..."):
                try:
                    demo_results = run_agent(sample_code, st.session_state.api_key)
                    st.success(f"✅ Agent completed! Ran {len(demo_results.get('agent_decision',[]))} tools automatically.")

                    # Show which tools ran
                    st.markdown("**Agent chose:**")
                    for t in demo_results.get("agent_decision", []):
                        st.markdown(f"- `{t}`")

                    # Show all results
                    tool_labels = {
                        "detect_bugs":      "🐛 Bug Detection",
                        "check_security":   "🔒 Security Analysis",
                        "suggest_refactor": "✨ Refactored Code",
                        "explain_code":     "📖 Code Explanation",
                        "generate_tests":   "🧪 Unit Tests",
                        "score_complexity": "📊 Complexity Score",
                    }
                    for tool_name, result in demo_results.items():
                        if tool_name == "agent_decision":
                            continue
                        label = tool_labels.get(tool_name, tool_name)
                        with st.expander(label, expanded=False):
                            st.markdown(result)

                except Exception as e:
                    st.error(f"Demo error: {e}")

    st.divider()

    # ── Why it's an Agent ─────────────────────────────────────────────────────
    st.markdown("### 💡 Why This Is an Agent (Not Just a Chatbot)")
    st.markdown("""
| Regular App | This Agent |
|---|---|
| You click "Check Bugs" manually | Agent decides to check bugs on its own |
| Same fixed steps every run | Adapts — different code = different tools |
| 1 AI call per click | Multiple coordinated AI calls |
| No reasoning | Agent reasons before acting |

The agent **thinks first, then acts** — that's what makes it powerful! 🚀
    """)

    st.markdown("### 🗂️ Project Files")
    st.code("""
ai-code-reviewer/
├── app.py          ← Streamlit UI (3 tabs)
├── agent.py        ← Orchestrator: decides & runs tools
├── tools.py        ← 6 tools (bug, security, refactor, explain, test, score)
└── requirements.txt  ← Only 2 libraries (50MB total)
    """)
