"""
test_campus_buddy.py
---------------------
Simple automated sanity check for the chatbot's core logic
(sanitize + get_response), without needing interactive input.

Run:
    python src/test_campus_buddy.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from campus_buddy import sanitize, get_response, EXIT_COMMANDS

TEST_CASES = [
    "  HeLLo  ",
    "Hi",
    "How are you?",
    "who are you",
    "when does the canteen open",
    "I have an EXAM tomorrow",
    "I'm so stressed about my assignment",
    "what time is it",
    "asdkjaskjd random gibberish",
    "bye",
]

print("Running Campus Buddy logic tests...\n")
for raw in TEST_CASES:
    clean = sanitize(raw)
    if clean in EXIT_COMMANDS:
        print(f"IN : {raw!r:35} -> [EXIT COMMAND DETECTED]")
        continue
    response = get_response(clean)
    print(f"IN : {raw!r:35} -> OUT: {response}")

print("\nAll test cases executed without errors.")
