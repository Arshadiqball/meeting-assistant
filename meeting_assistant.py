"""Summarize labeled meeting lines into decisions and actions."""
from __future__ import annotations

def summarize(lines: list[str]) -> dict:
    decisions = []
    actions = []
    for line in lines:
        lowered = line.lower()
        if lowered.startswith("decision:"):
            text = line.split(":", 1)[1].strip()
            if text:
                decisions.append(text)
        elif lowered.startswith("action:"):
            body = line.split(":", 1)[1]
            if "|" not in body:
                raise ValueError("an action needs an owner and a task")
            owner, task = [part.strip() for part in body.split("|", 1)]
            if not owner or not task:
                raise ValueError("an action needs an owner and a task")
            actions.append({"owner": owner, "task": task})
    if not decisions and not actions:
        raise ValueError("the note has no decision or action")
    follow = "Please confirm: " + "; ".join(item["task"] for item in actions) if actions else "Please confirm the decisions."
    return {"decisions": decisions, "actions": actions, "follow_up": follow}

def main() -> None:
    print(summarize(["Decision: ship the quote", "Action: Sam | send the quote"])["follow_up"])

if __name__ == "__main__":
    main()
