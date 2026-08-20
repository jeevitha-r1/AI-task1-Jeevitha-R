"""
campus_buddy.py
----------------
Project 1: Rule-Based AI Chatbot — "Campus Buddy"

A themed rule-based chatbot designed as a student's daily campus
companion.

Core Architecture:
    INPUT
       ↓
    SANITIZE
       ↓
    EXACT DICTIONARY LOOKUP
       ↓
    KEYWORD MATCHING
       ↓
    SPECIAL FUN MODULES
       ↓
    OUTPUT

Features:
    • Campus information
    • Canteen guidance
    • Library guidance
    • Bus information
    • Exam support
    • Assignment support
    • Internship tips
    • Mood check-ins
    • Joke Zone
    • Riddle Zone
    • Would You Rather
    • Tech Fun Facts
    • Motivational messages
    • Mini challenges
    • Study break suggestions
    • Time/date responses
    • Help command
    • Session statistics
    • Randomized responses

Run:
    python src/campus_buddy.py
"""

import sys
import random
import string
from datetime import datetime


# ================================================================
# 1. BASIC CONFIGURATION
# ================================================================

BOT_NAME = "Campus Buddy"

SESSION_START = datetime.now()

MESSAGE_COUNT = 0
FUN_COUNT = 0


# ================================================================
# 2. EXACT RESPONSE KNOWLEDGE BASE
# ================================================================
# This is the O(1) dictionary lookup layer.

EXACT_RESPONSES = {

    "hi":
        "Hey! Campus Buddy here. What is happening on campus today?",

    "hello":
        "Hello! How's your campus day going?",

    "hey":
        "Hey there! Need campus info or just here for a quick break?",

    "how are you":
        "Running at O(1) speed, thanks for asking! How are YOU doing?",

    "who are you":
        "I'm Campus Buddy — a rule-based campus companion built for "
        "student life.",

    "what can you do":
        "I can help with campus topics, study stress, assignments, "
        "internships, jokes, riddles, fun facts, mini challenges, "
        "and random student-life entertainment.",

    "thank you":
        "Anytime! That's what Campus Buddy is here for.",

    "thanks":
        "You're welcome! Now go conquer that assignment.",

    "good morning":
        "Good morning! May your code compile on the first attempt today.",

    "good afternoon":
        "Good afternoon! Hydration check. And yes, coffee does not "
        "completely count.",

    "good evening":
        "Good evening! Classes done? Brain still online?",

    "good night":
        "Good night! Save your files before sleeping. Future-you will "
        "thank you.",

    "help":
        "Try: joke, riddle, fun fact, motivation, challenge, "
        "would you rather, mood, canteen, library, bus, exam, "
        "assignment, internship, time, date, or stats.",

    "joke":
        "Why did the programmer quit his job? Because he didn't get "
        "arrays of benefits.",

    "tell me a joke":
        "Why was the computer cold? It left its Windows open.",

    "make me laugh":
        "I tried to organize my studies... but then my procrastination "
        "organized me.",

    "riddle":
        "Riddle time! I have keys but no locks, space but no room. "
        "What am I? Hint: you're probably using one right now.",

    "motivate me":
        "You don't need to finish everything today. Just make the next "
        "useful move.",

    "motivation":
        "Small progress is still progress. Open that file and start "
        "with one line.",

    "fun":
        "Fun mode activated! Try 'joke', 'riddle', 'fun fact', "
        "or 'challenge'.",

    "random":
        "Random mode activated! Ask me for a joke, fact, riddle, "
        "or challenge.",

    "stats":
        "Session statistics are available! Type 'show stats' to see them.",
}


# ================================================================
# 3. KEYWORD KNOWLEDGE BASE
# ================================================================
# Flexible second-pass matching.

KEYWORD_RESPONSES = {

    "canteen": [
        "The canteen is usually busiest around lunch. If you want "
        "less crowd, going a little earlier can help.",
        "Canteen mission detected! Grab food before the entire "
        "campus suddenly remembers that lunch exists.",
        "Student survival tip: food first, assignment panic later."
    ],

    "library": [
        "The library is a great escape when your room becomes a "
        "distraction zone.",
        "Need concentration? Find a quiet library corner, silence "
        "notifications, and give yourself one focused study block.",
        "Library mode: laptop open, phone silent, brain activated."
    ],

    "bus": [
        "For BMTC travel, check live timings on the day because "
        "Bengaluru traffic can completely change the journey.",
        "Peak traffic can make short distances surprisingly long. "
        "Keep some buffer time when travelling.",
        "Bus strategy: leave early, carry your essentials, and "
        "never underestimate Bengaluru traffic."
    ],

    "exam": [
        "Exam mode detected! Pick one topic, study it properly, "
        "then move to the next.",
        "Don't try to mentally carry the entire syllabus at once. "
        "Break it into small targets.",
        "Exam survival rule: understand first, memorize second, "
        "panic never."
    ],

    "stress": [
        "Student life can get intense. Take a short reset, then "
        "return to one manageable task.",
        "When everything feels urgent, choose the most important "
        "task and start there.",
        "Your brain is not a browser with unlimited tabs. Close "
        "some mental tabs."
    ],

    "stressed": [
        "Sounds like your brain has too many tabs open. Take a "
        "small break and restart one task at a time.",
        "A short walk, some water, and a few quiet minutes can "
        "help you reset before studying again.",
        "You don't have to solve your entire semester in one sitting."
    ],

    "assignment": [
        "Break the assignment into: understand, plan, implement, "
        "test, submit.",
        "Start with just 20 focused minutes. Starting is often "
        "harder than continuing.",
        "Assignment detected. Open the document first. That's "
        "already step one."
    ],

    "internship": [
        "Projects, GitHub activity, practical skills, and clear "
        "documentation can strengthen an internship profile.",
        "Keep track of what you build. A finished project is "
        "much easier to explain when you documented the process.",
        "Internship tip: don't just say you know something — build "
        "something that demonstrates it."
    ],

    "project": [
        "Project mode! A good project usually has a clear problem, "
        "useful solution, working implementation, and documentation.",
        "If your project feels huge, divide it into modules and "
        "finish one module at a time.",
        "Remember: a working simple project beats a brilliant "
        "project that never gets finished."
    ],

    "coding": [
        "Coding tip: when stuck, stop staring at the code and "
        "explain the problem in plain English.",
        "One bug at a time. Your compiler is not personally "
        "attacking you.",
        "Debugging is basically detective work where the suspect "
        "is usually one missing character."
    ],

    "python": [
        "Python says: indentation matters. Your future self says: "
        "please format the code too.",
        "Python is powerful, but remember — readable code is "
        "better than mysterious code."
    ],

    "java": [
        "Java tip: if your code has seventeen nested classes, "
        "perhaps it is time for a short walk.",
        "Java is verbose sometimes, but that can also make large "
        "programs easier to structure."
    ],

    "leetcode": [
        "LeetCode mode: understand the pattern before memorizing "
        "the solution.",
        "If a problem feels impossible, first identify the input, "
        "output, constraints, and likely pattern.",
        "Sliding window, two pointers, hash maps... the DSA gang "
        "has entered the chat."
    ],

    "attendance": [
        "Attendance detected. The percentage goes up much faster "
        "when you actually attend the class.",
        "Your attendance percentage has entered the conversation. "
        "Perhaps today is a good day to attend class."
    ],

    "class": [
        "Class mode activated. Notebook open, notifications off, "
        "brain hopefully online.",
        "If the lecture is difficult, write down the exact point "
        "where you got confused. That gives you something concrete "
        "to review later."
    ],

    "friend": [
        "Campus is easier when you have people to laugh with "
        "between classes.",
        "Send a friend a random 'how's life?' message. Small "
        "connections can make busy days better."
    ],

    "food": [
        "Food question detected. Campus productivity increases "
        "dramatically after feeding the student.",
        "Never underestimate the motivational power of a good meal."
    ],
}


# ================================================================
# 4. JOKE ZONE
# ================================================================

JOKES = [

    "Why did the programmer bring a ladder to class? "
    "Because the syllabus had too many levels.",

    "Why did the student stare at the computer for ten minutes? "
    "Because the assignment said 'look into the problem'.",

    "My code works perfectly. I have absolutely no idea why. "
    "Therefore, I am afraid to touch it.",

    "Why did the laptop go to therapy? "
    "Too many unresolved issues.",

    "What is a programmer's favorite place on campus? "
    "The debugging room — because that's where all the bugs live.",

    "Student: I finished my assignment. "
    "Also student: I have no idea how.",

    "Why do programmers prefer dark mode? "
    "Because light attracts bugs.",

    "Professor: Any questions? "
    "Student's brain: We have approximately 47.",

    "Why did the database break up with the application? "
    "There was no relationship consistency.",

    "My semester and my Wi-Fi have something in common: "
    "both become unstable at the worst possible time.",

    "I told my laptop I needed emotional support. "
    "It opened the task manager.",

    "Why did the student carry a pencil to the coding lab? "
    "For debugging in hard copy.",

    "The assignment deadline is tomorrow. "
    "The student: Tomorrow-me is extremely talented.",

    "Why did the compiler refuse to gossip? "
    "It doesn't support unnecessary statements.",

    "I have a joke about recursion. "
    "But first, I need to tell you a joke about recursion.",

    "Exam preparation has two stages: "
    "I'll start early, and WHY DID I NOT START EARLY?",

    "Why was the student's keyboard confident? "
    "It had all the right keys.",

    "My project has no bugs. "
    "It has undocumented features.",

    "Why did the student open 15 browser tabs? "
    "Research. The student then forgot which tab had the research.",

    "The best debugging strategy: "
    "stare at the screen until the bug gets embarrassed and leaves."
]


# ================================================================
# 5. RIDDLE ZONE
# ================================================================

RIDDLES = [

    (
        "I have keys but no locks, space but no room. What am I?",
        "A keyboard."
    ),

    (
        "I can be cracked, made, told, and played. What am I?",
        "A joke."
    ),

    (
        "The more you take, the more you leave behind. What am I?",
        "Footsteps."
    ),

    (
        "I have a face and two hands but no arms or legs. What am I?",
        "A clock."
    ),

    (
        "What gets wetter the more it dries?",
        "A towel."
    ),

    (
        "I speak without a mouth and hear without ears. What am I?",
        "An echo."
    ),

    (
        "What has many pages but is not a book?",
        "A calendar."
    ),

    (
        "What has a screen but cannot watch a movie by itself?",
        "A computer."
    )
]


# ================================================================
# 6. WOULD-YOU-RATHER ZONE
# ================================================================

WOULD_YOU_RATHER = [

    "Would you rather have unlimited Wi-Fi or unlimited snacks "
    "during exam week?",

    "Would you rather debug one giant program or solve 20 "
    "tiny coding problems?",

    "Would you rather attend an 8 AM class every day or have "
    "your assignment deadlines moved one day earlier?",

    "Would you rather have perfect attendance or perfect grades "
    "with zero attendance problems?",

    "Would you rather have a laptop with infinite battery or "
    "internet that never disconnects?",

    "Would you rather submit every assignment one week early "
    "or never have exams again?",

    "Would you rather understand every DSA pattern instantly "
    "or remember every formula perfectly?",

    "Would you rather get a surprise free period or a surprise "
    "free meal?"
]


# ================================================================
# 7. FUN FACT ZONE
# ================================================================

FUN_FACTS = [

    "The first computer bug was an actual moth found in a relay "
    "of the Harvard Mark II computer.",

    "The word 'algorithm' comes from the name of mathematician "
    "Muhammad ibn Musa al-Khwarizmi.",

    "Python was named after the comedy group Monty Python, "
    "not the snake.",

    "The '@' symbol existed long before email became popular.",

    "A binary system uses only two digits: 0 and 1.",

    "The first version of the World Wide Web was created by "
    "Tim Berners-Lee.",

    "QR codes were originally developed for tracking automobile "
    "parts.",

    "The keyboard layout most people use is called QWERTY.",

    "The term 'debugging' became associated with removing "
    "computer errors after an actual moth incident.",

    "A compiler translates source code into a form that a "
    "computer can execute or further process.",

    "Hash tables can provide very fast average-case lookups, "
    "which is why dictionaries are useful in many programs.",

    "The internet and the World Wide Web are not exactly the "
    "same thing. The Web runs on top of internet infrastructure."
]


# ================================================================
# 8. MOTIVATION ZONE
# ================================================================

MOTIVATION = [

    "You don't need a perfect day. You need one useful step.",

    "Start messy. Improve later.",

    "Twenty focused minutes can beat two hours of distracted work.",

    "Your current difficulty is not proof that you cannot learn it.",

    "Don't compare your chapter one with someone else's chapter ten.",

    "A failed test case is information, not an identity.",

    "If the task feels huge, make the first step ridiculously small.",

    "Open the notebook. Open the IDE. Start.",

    "Consistency is more powerful than occasional bursts of motivation.",

    "One concept understood properly is better than ten concepts "
    "memorized badly.",

    "You are allowed to take breaks. Just remember to come back.",

    "Future-you will appreciate what present-you starts today."
]


# ================================================================
# 9. MINI CHALLENGE ZONE
# ================================================================

CHALLENGES = [

    "Mini challenge: Solve one easy coding problem without checking "
    "the solution first.",

    "Mini challenge: Study for 15 focused minutes with your phone "
    "away from your desk.",

    "Mini challenge: Explain one concept you learned today in "
    "three sentences.",

    "Mini challenge: Clean one folder on your laptop.",

    "Mini challenge: Write one useful comment in your current project.",

    "Mini challenge: Find and fix one small bug in your code.",

    "Mini challenge: Read one page of your notes and summarize it "
    "without looking back.",

    "Mini challenge: Commit your latest working project version "
    "to Git after checking it properly.",

    "Mini challenge: Close five unnecessary browser tabs.",

    "Mini challenge: Write tomorrow's top three academic tasks."
]


# ================================================================
# 10. STUDY BREAK ZONE
# ================================================================

BREAK_IDEAS = [

    "Take a short walk and look away from your screen for a while.",

    "Drink some water and stretch your shoulders.",

    "Stand up, move around, then return to your task.",

    "Look outside for a few minutes and let your eyes rest.",

    "Put your phone away and take a quiet screen-free break.",

    "Listen to one song, then return to your study session.",

    "Get a small snack and restart with one simple task.",

    "Take a few slow breaths and reset your workspace."
]


# ================================================================
# 11. LIGHT STUDENT ROASTS
# ================================================================
# Friendly, non-personal humor only.

LIGHT_ROASTS = [

    "Your assignment deadline isn't approaching. "
    "It's already standing behind you.",

    "You opened the IDE. That's progress. "
    "Now maybe open the project too.",

    "Your code has fewer comments than your group chat has messages.",

    "You said 'I'll do it after one episode.' "
    "The semester has entered the chat.",

    "Your browser has 27 tabs open and somehow none of them "
    "contain the assignment.",

    "Your laptop fan has started sounding like it is preparing "
    "for takeoff.",

    "You don't have procrastination. "
    "You have extremely advanced task scheduling."
]


# ================================================================
# 12. MOOD RESPONSES
# ================================================================

MOOD_RESPONSES = {

    "happy": [
        "Nice! Keep that energy going.",
        "That's good to hear! Enjoy the good moment."
    ],

    "sad": [
        "Sorry you're having a rough moment. Take things one "
        "small step at a time.",
        "Bad moments happen. Give yourself some breathing room "
        "and focus on the next manageable thing."
    ],

    "tired": [
        "Sounds like your brain needs a reset. A proper break "
        "can be more useful than forcing another hour.",
        "Tired brain detected. Consider pausing before continuing."
    ],

    "angry": [
        "Take a moment before making any big decisions. Reset first.",
        "Sounds frustrating. Step away briefly and return when "
        "things feel calmer."
    ],

    "good": [
        "Awesome! Keep the momentum going.",
        "Glad to hear that! What's the next mission?"
    ]
}


# ================================================================
# 13. EXIT COMMANDS
# ================================================================

EXIT_COMMANDS = {
    "exit",
    "quit",
    "bye",
    "goodbye",
    "see you",
    "close"
}


# ================================================================
# 14. DEFAULT RESPONSES
# ================================================================

DEFAULT_RESPONSES = [

    "I didn't quite catch that. Try 'help' to see what I can do.",

    "Hmm... my rule book doesn't contain that one yet. "
    "Try asking about campus life or type 'fun'.",

    "I'm still a rule-based bot, so I work best with topics "
    "I've been taught.",

    "That question escaped my current knowledge base. "
    "Try rephrasing it.",

    "404: Response not found. But my sense of humor is still online."
]


# ================================================================
# 15. INPUT SANITIZATION
# ================================================================

def sanitize(raw_input: str) -> str:
    """
    INPUT PROCESSING

    Converts input into a normalized form.

    Example:
        '  HELLO!!!  '
        becomes:
        'hello'
    """

    cleaned = raw_input.lower().strip()

    cleaned = cleaned.rstrip(
        string.punctuation
    ).strip()

    return cleaned


# ================================================================
# 16. JOKE FUNCTION
# ================================================================

def tell_joke():
    """Return a random student-friendly joke."""

    global FUN_COUNT

    FUN_COUNT += 1

    return random.choice(JOKES)


# ================================================================
# 17. RIDDLE FUNCTION
# ================================================================

def tell_riddle():
    """Return a random riddle."""

    global FUN_COUNT

    FUN_COUNT += 1

    question, answer = random.choice(RIDDLES)

    return (
        f"🧩 RIDDLE:\n"
        f"{question}\n\n"
        f"💡 Answer: {answer}"
    )


# ================================================================
# 18. WOULD-YOU-RATHER FUNCTION
# ================================================================

def would_you_rather():
    """Return a random campus-themed choice."""

    global FUN_COUNT

    FUN_COUNT += 1

    return (
        "🎲 WOULD YOU RATHER?\n"
        + random.choice(WOULD_YOU_RATHER)
    )


# ================================================================
# 19. FUN FACT FUNCTION
# ================================================================

def fun_fact():
    """Return a random technology fact."""

    global FUN_COUNT

    FUN_COUNT += 1

    return (
        "🧠 TECH FUN FACT:\n"
        + random.choice(FUN_FACTS)
    )


# ================================================================
# 20. MOTIVATION FUNCTION
# ================================================================

def motivate():
    """Return a random motivational message."""

    global FUN_COUNT

    FUN_COUNT += 1

    return (
        "✨ CAMPUS BOOST:\n"
        + random.choice(MOTIVATION)
    )


# ================================================================
# 21. CHALLENGE FUNCTION
# ================================================================

def mini_challenge():
    """Return a random productive challenge."""

    global FUN_COUNT

    FUN_COUNT += 1

    return (
        "🎯 MINI CHALLENGE:\n"
        + random.choice(CHALLENGES)
    )


# ================================================================
# 22. BREAK FUNCTION
# ================================================================

def suggest_break():
    """Return a simple screen-break suggestion."""

    global FUN_COUNT

    FUN_COUNT += 1

    return (
        "🌿 QUICK RESET:\n"
        + random.choice(BREAK_IDEAS)
    )


# ================================================================
# 23. LIGHT ROAST FUNCTION
# ================================================================

def light_roast():
    """Return a harmless student-life roast."""

    global FUN_COUNT

    FUN_COUNT += 1

    return (
        "😎 CAMPUS ROAST:\n"
        + random.choice(LIGHT_ROASTS)
    )


# ================================================================
# 24. MOOD FUNCTION
# ================================================================

def mood_response(clean_input):
    """Detect simple mood words."""

    for mood, responses in MOOD_RESPONSES.items():

        if mood in clean_input:

            return random.choice(responses)

    return None


# ================================================================
# 25. TIME FUNCTION
# ================================================================

def current_time():
    """Return the current local system time."""

    now = datetime.now()

    return (
        f"⏰ Current time: "
        f"{now.strftime('%I:%M %p')}"
    )


# ================================================================
# 26. DATE FUNCTION
# ================================================================

def current_date():
    """Return the current date."""

    now = datetime.now()

    return (
        f"📅 Today is "
        f"{now.strftime('%A, %d %B %Y')}."
    )


# ================================================================
# 27. HELP FUNCTION
# ================================================================

def show_help():
    """Display available chatbot commands."""

    return """
╔════════════════════════════════════════════════════╗
║                 CAMPUS BUDDY HELP                 ║
╠════════════════════════════════════════════════════╣
║ CAMPUS                                             ║
║  • canteen                                        ║
║  • library                                        ║
║  • bus                                             ║
║  • class                                           ║
║  • attendance                                     ║
║                                                    ║
║ ACADEMICS                                          ║
║  • exam                                            ║
║  • assignment                                     ║
║  • project                                        ║
║  • coding                                         ║
║  • internship                                     ║
║  • leetcode                                       ║
║                                                    ║
║ MIND REFRESHMENT                                   ║
║  • joke                                            ║
║  • riddle                                          ║
║  • fun fact                                        ║
║  • motivation                                     ║
║  • challenge                                       ║
║  • would you rather                               ║
║  • roast                                           ║
║  • break                                           ║
║  • fun                                              ║
║                                                    ║
║ UTILITIES                                          ║
║  • time                                            ║
║  • date                                            ║
║  • mood                                            ║
║  • stats                                           ║
║  • help                                            ║
║                                                    ║
║ EXIT                                               ║
║  • exit / quit / bye                              ║
╚════════════════════════════════════════════════════╝
"""


# ================================================================
# 28. SESSION STATISTICS
# ================================================================

def show_stats():
    """Display simple session statistics."""

    duration = datetime.now() - SESSION_START

    return (
        "\n📊 SESSION STATISTICS\n"
        "-----------------------------\n"
        f"Messages processed : {MESSAGE_COUNT}\n"
        f"Fun interactions   : {FUN_COUNT}\n"
        f"Session duration   : {duration.seconds} seconds\n"
        f"Bot name           : {BOT_NAME}\n"
    )


# ================================================================
# 29. SPECIAL FUN COMMAND ROUTER
# ================================================================

def fun_command(clean_input):
    """
    Handles entertainment and utility commands before the
    general knowledge-base matching layer.
    """

    if clean_input in {
        "joke",
        "tell me a joke",
        "make me laugh",
        "jokes"
    }:
        return tell_joke()

    if clean_input in {
        "riddle",
        "riddle me",
        "give me a riddle"
    }:
        return tell_riddle()

    if clean_input in {
        "fun fact",
        "fun facts",
        "fact",
        "tech fact"
    }:
        return fun_fact()

    if clean_input in {
        "motivate me",
        "motivation",
        "motivate",
        "inspire me"
    }:
        return motivate()

    if clean_input in {
        "challenge",
        "give me a challenge",
        "mini challenge"
    }:
        return mini_challenge()

    if clean_input in {
        "break",
        "study break",
        "take a break"
    }:
        return suggest_break()

    if clean_input in {
        "roast",
        "roast me",
        "student roast"
    }:
        return light_roast()

    if clean_input in {
        "would you rather",
        "wyr"
    }:
        return would_you_rather()

    return None


# ================================================================
# 30. MAIN RESPONSE ENGINE
# ================================================================

def get_response(clean_input: str) -> str:
    """
    PROCESS STAGE

    Response priority:

        1. Special command
        2. Exact dictionary match
        3. Keyword scan
        4. Mood detection
        5. Time/date
        6. Default response
    """

    global MESSAGE_COUNT

    MESSAGE_COUNT += 1

    # ------------------------------------------------------------
    # LEVEL 1: SPECIAL COMMANDS
    # ------------------------------------------------------------

    special_response = fun_command(clean_input)

    if special_response is not None:
        return special_response

    # ------------------------------------------------------------
    # LEVEL 2: EXACT DICTIONARY MATCH
    # ------------------------------------------------------------

    if clean_input in EXACT_RESPONSES:

        return EXACT_RESPONSES[
            clean_input
        ]

    # ------------------------------------------------------------
    # LEVEL 3: KEYWORD SCAN
    # ------------------------------------------------------------

    for keyword, responses in KEYWORD_RESPONSES.items():

        if keyword in clean_input:

            return random.choice(
                responses
            )

    # ------------------------------------------------------------
    # LEVEL 4: MOOD DETECTION
    # ------------------------------------------------------------

    mood_reply = mood_response(
        clean_input
    )

    if mood_reply is not None:

        return mood_reply

    # ------------------------------------------------------------
    # LEVEL 5: TIME
    # ------------------------------------------------------------

    if "time" in clean_input:

        return current_time()

    # ------------------------------------------------------------
    # LEVEL 6: DATE
    # ------------------------------------------------------------

    if (
        "date" in clean_input
        or "today" in clean_input
        or "day is it" in clean_input
    ):

        return current_date()

    # ------------------------------------------------------------
    # LEVEL 7: RANDOM FUN REQUEST
    # ------------------------------------------------------------

    if (
        "entertain" in clean_input
        or "bored" in clean_input
        or "boring" in clean_input
    ):

        return random.choice([
            tell_joke(),
            fun_fact(),
            mini_challenge(),
            would_you_rather()
        ])

    # ------------------------------------------------------------
    # LEVEL 8: DEFAULT RESPONSE
    # ------------------------------------------------------------

    return random.choice(
        DEFAULT_RESPONSES
    )


# ================================================================
# 31. WELCOME BANNER
# ================================================================

def print_banner():

    print()
    print("=" * 62)
    print("                 🎓 CAMPUS BUDDY")
    print("=" * 62)
    print("        Your Rule-Based AI Campus Companion")
    print()
    print("  📚 Study     😂 Fun       🚌 Campus")
    print("  🧠 Facts     🎯 Challenges 💬 Support")
    print()
    print("  Type 'help' to explore everything I can do.")
    print("  Type 'exit' to end the session.")
    print("=" * 62)
    print()


# ================================================================
# 32. START MESSAGE
# ================================================================

def print_start_message():

    print(
        f"{BOT_NAME}: Hey! 👋 I'm Campus Buddy."
    )

    print(
        "I can help with campus topics or give you "
        "a quick mental refresh."
    )

    print(
        "Try: 'joke', 'riddle', 'fun fact', "
        "or 'challenge'."
    )

    print()


# ================================================================
# 33. CHAT LOOP
# ================================================================

def run_chat():

    print_banner()

    print_start_message()

    while True:

        try:

            raw_input_text = input(
                "You: "
            )

        except EOFError:

            print(
                f"\n{BOT_NAME}: "
                "Session ended. Take care! 👋"
            )

            break

        except KeyboardInterrupt:

            print(
                f"\n{BOT_NAME}: "
                "Chat interrupted. See you later! 👋"
            )

            break

        # --------------------------------------------------------
        # INPUT SANITIZATION
        # --------------------------------------------------------

        clean_input = sanitize(
            raw_input_text
        )

        # --------------------------------------------------------
        # EMPTY INPUT
        # --------------------------------------------------------

        if not clean_input:

            print(
                f"{BOT_NAME}: "
                "Say something — I'm listening! 👀"
            )

            continue

        # --------------------------------------------------------
        # EXIT
        # --------------------------------------------------------

        if clean_input in EXIT_COMMANDS:

            print()

            print(
                f"{BOT_NAME}: "
                "Goodbye! 👋"
            )

            print(
                "Keep learning, keep building, "
                "and don't forget to take breaks. 🎓"
            )

            print()

            break

        # --------------------------------------------------------
        # HELP
        # --------------------------------------------------------

        if clean_input == "help":

            print(
                show_help()
            )

            continue

        # --------------------------------------------------------
        # STATS
        # --------------------------------------------------------

        if clean_input in {
            "stats",
            "show stats",
            "my stats"
        }:

            print(
                show_stats()
            )

            continue

        # --------------------------------------------------------
        # RESPONSE
        # --------------------------------------------------------

        reply = get_response(
            clean_input
        )

        print(
            f"{BOT_NAME}: {reply}"
        )

        print()


# ================================================================
# 34. PROGRAM ENTRY POINT
# ================================================================

if __name__ == "__main__":

    run_chat()