Simple Agent: Calculator + Memory Agent
🔹 What it does

A very simple agent that:

Accepts a user query in natural language (e.g., “What is 25 * 7 + 100?”).

Parses the query → extracts numbers & operators.

Uses a Calculator tool to compute.

Stores each conversation turn in Memory.

Runs locally with Python + Streamlit (no API keys or external models).

This is a minimal example (no LLMs yet), but it shows the basic agent loop:
➡️ Input → Tool Selection → Execution → Memory → Output

🚀 How to Run

Make folder simple_agent/, add above files.

Install deps:

pip install -r requirements.txt


Run Streamlit app:

streamlit run app.py


Open browser → You’ll see a text box.
Example:

What is 25 * 7 + 100?


Agent → The result is 275
