# Campus Buddy — Rule-Based AI Chatbot

A rule-based chatbot themed as a REVA University student's daily
companion in Bengaluru — it answers questions about canteen timings,
library hours, buses, exam stress, and assignments, using pure
control-flow logic (no ML/LLM involved).

## Why this angle

Rather than a generic "hello/how are you/bye" demo bot, this one is
built around a specific persona and real use-cases a student would
actually want — canteen crowd timing, library quiet hours, BMTC bus
advice, and an exam/assignment stress check-in. It also layers in a
small "personality" touch (randomized phrasing per topic, a time-aware
easter egg) instead of returning the exact same line every time.

## How it works (matches the IPO model)

1. **Input** — a continuous `while True` loop reads raw text from the
   user.
2. **Process**
   - **Sanitize**: lowercase, strip whitespace, and drop trailing
     punctuation (`"How are you?"` → `"how are you"`).
   - **Exact match**: check the sanitized input against a dictionary
     of exact phrases first — O(1) lookup, same pattern taught in the
     slides (`responses.get(user_input, default)`).
   - **Keyword fallback**: if there's no exact match, scan for topic
     keywords (`canteen`, `library`, `bus`, `exam`, `stressed`,
     `assignment`, `internship`) inside the sentence — this is the
     "nested condition" layer that gives the bot some flexibility
     beyond rigid exact matches.
   - **Default fallback**: if nothing matches, return one of several
     randomized "I don't understand" responses.
3. **Output** — print the reply, loop back to Input, until the user
   types an exit command (`exit`, `quit`, `bye`, `goodbye`, `see you`).

## Project structure

```
campus-chatbot/
├── src/
│   ├── campus_buddy.py        # main chatbot program
│   └── test_campus_buddy.py   # automated logic test (no interaction needed)
└── README.md
```

## How to run

No external dependencies — pure Python standard library.

```bash
# Run the interactive chatbot
python src/campus_buddy.py

# Run the automated logic tests (useful to demo without typing live)
python src/test_campus_buddy.py
```

## Example conversation

```
Campus Buddy: Hi! I'm your campus assistant. Ask me anything about
              canteen, library, buses, exams, or assignments.
You: hello
Campus Buddy: Hello! How's your day at REVA going so far?
You: canteen timing
Campus Buddy: The main canteen usually gets crowded 12:30-1:30 PM —
              go a little earlier if you want a table.
You: I have an exam tomorrow and I'm stressed
Campus Buddy: That's understandable — B.Tech workload is a lot. Have
              you taken a short break today?
You: bye
Campus Buddy: Goodbye! Good luck with your projects.
```

## Key requirements covered

- [x] Handles greetings and exit commands
- [x] Uses control-flow logic for responses (dictionary lookup +
      keyword-based nested conditions, not one long if-elif ladder)
- [x] Runs in a continuous loop until an explicit exit command
- [x] Input sanitization (case + whitespace + punctuation)
- [x] 5+ distinct intents (canteen, library, bus, exam, stressed,
      assignment, internship, plus general greeting/identity intents)
- [x] Default fallback response for unrecognized input

## Key skills demonstrated

- Control flow and decision-making logic
- Dictionary-based (hash map) lookups vs. if-elif chains, and why the
  former scales better
- Input sanitization / normalization
- Basic "personality" design (varied responses, contextual replies)
