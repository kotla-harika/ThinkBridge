# AI Usage Disclosure

## AI assistance
AI assistance may be used during development to:
- Explain Streamlit, Python and SQLite concepts.
- Suggest project structure and starter code.
- Review error messages and propose debugging steps.
- Improve documentation and test scenarios.

## What was checked
Before submission, the developer should:
- Run the application locally and test both Coach and Learner flows.
- Create a challenge, submit a learner response and verify it appears in the Coach view.
- Restart the app and verify data persists in SQLite.
- Review generated code and understand each file and function.
- Check that no API keys, passwords or private data are committed.

## What the current prototype does
The current feedback module (`thinkbridge/feedback.py`) uses explicit keyword and response-length heuristics. It does not call an external AI service. Its score is a basic demonstration signal and must not be presented as a validated measure of reasoning ability.

## Human responsibility
AI-generated suggestions are reviewed and adapted by the developer. The developer remains responsible for correctness, privacy, testing and the final submission. Any future LLM integration must be disclosed, tested for biased or unsupported feedback, and kept separate from clinical decisions.
