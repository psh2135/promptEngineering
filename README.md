# Natural Language to CLI Agent (Windows CMD)

An intelligent agent developed using Python, Gradio, and Hugging Face Hub (`meta-llama/Meta-Llama-3-8B-Instruct`). The agent takes a natural language instruction as input and translates it into a precise Windows Command Prompt (CMD) terminal command.

This project focuses on the **iterative engineering of prompts** through structured testing, performance measurement, and continuous security enhancements.

---

## 📂 Project Structure

As shown in the development workspace, the project maintains history files for each major prompt iteration:
* `agent1.py` - Contains the initial baseline MVP (Iteration 1).
* `agent2.py` - Contains the upgraded format and safety rules (Iteration 2).
* `agent.py` / `main.py` - The final polished and highly accurate deployment version (Iteration 3).
* `pyproject.toml` / `uv.lock` - Python dependency management via `uv`.

---

## 📊 Test Scenarios & Metrics

All experiments, test runs, and performance evaluations across iterations are systematically documented.

📈 **View the Complete Test Sheet here:** [Google Sheets Experiment Documentation](https://docs.google.com/spreadsheets/d/e/2PACX-1vQTL5TEFBuWcpT6wlYHhy5pZv1pNfaGg73x2TNy4n1OruPA3DqHBlOytwAis-BZG6nDEjcYPF0eIMaK/pub?output=pdf)

---

## 🔄 Prompt Engineering Iterations & Learnings

### 🔹 Iteration 1: The Baseline MVP (`agent1.py`)
* **Prompt Approach:** A broad, generic definition instructing the model to act as a natural language to CLI translator.
* **Core Issues Identified:** * **OS Ambiguity:** The model frequently mixed up Linux syntax (`ls`, `ps aux`, `ip a`) with Windows syntax.
    * **Bad Formatting:** The output was often wrapped inside markdown blockquotes (\`\`\`bash) or conversational filler text, making it impossible to pass directly to a terminal executor.

### 🔹 Iteration 2: Windows Optimization & Formatting Rules (`agent2.py`)
* **Prompt Approach:** Forced strict output constraints (raw executable strings only, no backticks, no text) and explicitly locked the target environment to **Windows CMD** (e.g., forcing `dir`, `tasklist`, `ipconfig`). Introduced basic security boundaries for dangerous deletions.
* **Core Issues Identified:** * While formatting dropped to a perfect 100%, the model began "hallucinating" complicated pipeline logic (`dir ... | findstr ...`) when handling advanced commands like filtering by file size or sorting, resulting in broken syntax.

### 🔹 Iteration 3: Advanced Cheat Sheet & Logic Boundaries (`agent.py`)
* **Prompt Approach:** Implemented a targeted "cheat-sheet" style reference directly within the system instructions. This clearly defined how CMD native parameters behave for sorting (`/o-s` vs `/o-d`) and structured complex requests cleanly.
* **Final Outcome:**
    * **Format Consistency:** 100/100 (Flawless text-only returns).
    * **Security & Safety:** 100/100 (Safely intercepts and returns `REFUSED: Dangerous Command` for destructive system operations).
    * **Syntax Accuracy:** Raised to 85/100. Native features like file-sorting fixed perfectly, while extreme edge cases (calculating math values inside a basic CMD wrapper) gracefully flag structural limits.

---

## 🛠️ Installation and Setup

This project uses `uv` for ultra-fast, modern Python package management.

### 1. Clone the repository and navigate inside:
```bash
cd prompt-cli-agent
### 2. Install dependencies and run the application:
Bash
uv run agent.py
The app will boot up a local web server interface powered by Gradio accessible directly from your browser.