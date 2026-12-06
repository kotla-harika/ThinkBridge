import os

def evaluate_response(answer: str, criteria: str = "") -> dict:
    """Transparent starter evaluator. It scores observable reasoning signals, not correctness."""
    text = answer.strip()
    words = text.split()
    lower = text.lower()
    signals = {
        "problem framing": any(x in lower for x in ["problem", "issue", "cause", "because"]),
        "evidence or assumptions": any(x in lower for x in ["data", "evidence", "assume", "feedback", "metric"]),
        "options": any(x in lower for x in ["option", "alternative", "could", "might", "approach"]),
        "reasoning": any(x in lower for x in ["because", "therefore", "reason", "impact", "would"]),
        "next steps": any(x in lower for x in ["first", "next", "measure", "test", "monitor", "step"]),
    }
    score = min(100, 30 + sum(signals.values()) * 12 + (8 if len(words) >= 100 else 0))
    present = [k for k, v in signals.items() if v]
    missing = [k for k, v in signals.items() if not v]
    if len(words) < 50:
        score = min(score, 55)
    feedback = (
        f"Your response shows evidence of {', '.join(present) if present else 'an initial idea'}. "
        "The score reflects the presence of reasoning elements, not whether your conclusion is objectively correct."
    )
    if missing:
        suggestion = "Strengthen your next response by adding: " + ", ".join(missing) + "."
    else:
        suggestion = "You covered the main reasoning elements. Next, make your assumptions explicit and explain how you would test whether your recommendation worked."
    return {"score": int(score), "feedback": feedback, "suggestion": suggestion}
