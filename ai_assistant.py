#!/usr/bin/env python3
"""Lightweight terminal AI assistant (rule-based) with conversation memory."""
from __future__ import annotations

import datetime
import random
import textwrap


GREETING_KEYWORDS = {"hi", "hello", "hey", "yo", "sup"}
HELP_KEYWORDS = {"help", "commands", "usage"}
TIME_KEYWORDS = {"time", "date", "day"}
EXIT_KEYWORDS = {"exit", "quit", "bye", "goodbye"}

DEFAULT_PROMPTS = [
    "Tell me more about that.",
    "What outcome are you hoping for?",
    "What have you tried so far?",
    "If you had to summarize that in one sentence, what would it be?",
]


def normalize(text: str) -> str:
    return "".join(ch.lower() if ch.isalnum() or ch.isspace() else " " for ch in text).strip()


def is_any_keyword(text: str, keywords: set[str]) -> bool:
    tokens = set(normalize(text).split())
    return not tokens.isdisjoint(keywords)


def reply(user_input: str, memory: list[str]) -> str:
    if is_any_keyword(user_input, GREETING_KEYWORDS):
        return random.choice([
            "Hey! How can I help you today?",
            "Hello! What are you working on?",
            "Hi there! Tell me what you need.",
        ])

    if is_any_keyword(user_input, HELP_KEYWORDS):
        return textwrap.dedent(
            """
            I can:
            - Answer questions
            - Brainstorm ideas
            - Summarize what you tell me
            Type 'exit' to quit.
            """
        ).strip()

    if is_any_keyword(user_input, TIME_KEYWORDS):
        now = datetime.datetime.now()
        return f"It is {now:%A, %B %d, %Y at %I:%M %p}."

    if memory:
        last = memory[-1]
        return (
            f"You said: '{user_input}'. Earlier you mentioned '{last}'. "
            f"{random.choice(DEFAULT_PROMPTS)}"
        )

    return f"You said: '{user_input}'. {random.choice(DEFAULT_PROMPTS)}"


def main() -> None:
    print("AI Assistant (local, rule-based)\nType 'help' for commands, 'exit' to quit.\n")
    memory: list[str] = []
    while True:
        user_input = input("You: ").strip()
        if not user_input:
            print("Assistant: I didn't catch that—try again.")
            continue
        if is_any_keyword(user_input, EXIT_KEYWORDS):
            print("Assistant: Goodbye!")
            break
        response = reply(user_input, memory)
        memory.append(user_input)
        print(f"Assistant: {response}")


if __name__ == "__main__":
    main()
