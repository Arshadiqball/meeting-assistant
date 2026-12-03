import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import meeting_assistant as m
class MeetingTests(unittest.TestCase):
    def test_decisions_and_owners(self):
        result = m.summarize(["Decision: ship the quote", "Action: Sam | send the quote", "hello"])
        self.assertEqual(result["decisions"], ["ship the quote"])
        self.assertEqual(result["actions"], [{"owner": "Sam", "task": "send the quote"}])
        self.assertIn("send the quote", result["follow_up"])

    def test_a_bare_note_and_a_broken_action_are_rejected(self):
        with self.assertRaises(ValueError):
            m.summarize(["hello there"])
        with self.assertRaises(ValueError):
            m.summarize(["Action: Sam"])
