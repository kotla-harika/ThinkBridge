# ThinkBridge – Coaching Without a Conversation

ThinkBridge is a multi-user prototype that allows a coach to create structured thinking challenges and a learner to respond independently. The platform passes the challenge and feedback between users; it does not provide a direct chat channel.

## Problem
Traditional coaching often depends on synchronous conversations. ThinkBridge explores asynchronous coaching: a coach defines the thinking task, a learner responds independently, and the platform returns structured feedback and records progress.

## Features
- Coach workspace to create challenges and define success criteria.
- Learner workspace to view challenges and submit written responses.
- Transparent rubric-based feedback on observable reasoning elements.
- SQLite persistence for challenges and submissions.
- Coach review view and basic progress metrics.
- No direct coach–learner messaging.

## Technology
- Python
- Streamlit
- SQLite
- Pandas (included for future reporting extensions)

## Run locally
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows PowerShell
   .\\venv\\Scripts\\Activate.ps1
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app:
   ```bash
   streamlit run app.py
   ```

The app opens in your browser. Select **Coach** in the sidebar to create a challenge. Then select **Learner** to submit an answer. Switch back to Coach to review the submission.

## Data storage
The app creates `thinkbridge.db` automatically in the project folder. It stores challenge prompts, learner display names, responses, scores and feedback. This is a local demo database; do not use real personal or sensitive information.

## Important limitations and assumptions
- This is a functional prototype, not a production multi-tenant service.
- Role selection is a demo switch, not secure authentication. Production deployment needs accounts, authorization and audit logs.
- The initial evaluator is a transparent heuristic rubric, not a validated AI model and not a measure of intelligence.
- Scores indicate the presence of selected reasoning signals; they do not establish that an answer is correct or that thinking has improved.
- To measure improvement reliably, run repeated comparable challenges and compare rubric dimensions over time.
- The product is not a clinical or mental-health assessment.

## Next steps
- Add secure coach/learner accounts and assignment controls.
- Add an optional LLM feedback provider with clear human review and safeguards.
- Store rubric dimension scores separately and chart changes across repeated exercises.
- Add challenge versioning, exportable reports and accessibility testing.
- Conduct usability testing with coaches and learners.
  ##  ## Demo Video

[Watch ThinkBridge Project Demo](https://drive.google.com/file/d/1kK8Z976sN5G_rOQ-mfwjwNDULLtzv9we/view?usp=sharing)
