# Running the IAG Core interface

## Requirements

- Python 3.10 or later
- Internet access only to install the Streamlit package (the app itself makes no network calls)

## Setup

```bash
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install the interface dependency:

```bash
pip install -r requirements.txt
```

Start the local interface:

```bash
streamlit run app.py
```

Streamlit opens the application in your browser, normally at `http://localhost:8501`.

## Use

Enter an illustrative proposal, affected groups, a human-rights impact description, and evidence references. Run the simulation to see the rule-based reviewer assessments, blocking reasons, disagreement flag, and JSON audit record.

The app stores audit entries in `data/audit.jsonl` on the local machine. Treat that file as an editable research log, not tamper-proof evidence. Do not enter personal, confidential, or sensitive information.

## Safety and limitations

This is not an AI-powered decision-maker. Reviewers are deterministic Python rules. A clear result is not an approval, legal opinion, policy authorization, or proof of safety. Real-world action requests are blocked by the core. The interface must not be used to decide eligibility, guilt, penalties, public benefits, procurement awards, or other decisions affecting individuals or organizations.
