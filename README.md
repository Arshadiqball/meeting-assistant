# Meeting Assistant

A meeting assistant for lines your notes already marked. A decision starts with Decision. An action is Action: owner | task.

Pull decisions and owned action items out of meeting lines, then draft the follow-up.

## Features

- Decisions stay in order.
- Each action has an owner and a task.
- The follow-up lists the tasks.
- A note with neither is rejected.

## Quick start

```bash
python meeting_assistant.py
python test_meeting_assistant.py
```

## Example

```python
from meeting_assistant import summarize
print(summarize(['Decision: ship the quote','Action: Sam | send the quote'])['actions'][0]['owner'])
```

## How it fits together

Unmarked sentences are ignored so the summary cannot invent a decision. The follow-up is a draft for the person who ran the meeting.

## Limits

This does not join a call or record audio. Pass the transcript lines after they are labeled, or label them as you review.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
