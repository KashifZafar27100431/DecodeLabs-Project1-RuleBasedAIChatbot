"""Project 1: Rule-Based AI Chatbot.

The bot works without API keys, paid services, or third-party Python packages.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass


DEFAULT_FALLBACK = (
    "I do not understand that yet. Try 'help' to see the inputs I know."
)
EXIT_RESPONSE = "Goodbye. Chatbot loop ended cleanly."


@dataclass(frozen=True)
class Intent:
    aliases: tuple[str, ...]
    response: str


@dataclass(frozen=True)
class ChatResult:
    message: str
    should_exit: bool = False
    source: str = "rule"


INTENTS: dict[str, Intent] = {
    "greeting": Intent(
        aliases=("hello", "hi", "hey", "good morning", "good evening"),
        response="Hello. I am a rule-based AI chatbot.",
    ),
    "identity": Intent(
        aliases=("who are you", "what is your name", "name"),
        response="I am LogicBot, a deterministic chatbot built with explicit rules.",
    ),
    "status": Intent(
        aliases=("how are you", "how are you doing", "are you ok"),
        response="I am running normally and ready to answer predefined inputs.",
    ),
    "help": Intent(
        aliases=("help", "commands", "what can you do"),
        response=(
            "Try: hello, who are you, how are you, what is ai, project, "
            "thanks, joke, or exit."
        ),
    ),
    "ai_definition": Intent(
        aliases=("what is ai", "whats ai", "define ai", "artificial intelligence"),
        response=(
            "Artificial intelligence is the practice of making software perform "
            "tasks that usually require human-like reasoning or decision making."
        ),
    ),
    "project": Intent(
        aliases=("project", "project 1", "assignment", "what is this project"),
        response=(
            "Project 1 is a rule-based chatbot that uses sanitized input, "
            "dictionary lookups, fallback handling, and a clean exit command."
        ),
    ),
    "thanks": Intent(
        aliases=("thanks", "thank you", "thankyou"),
        response="You are welcome.",
    ),
    "joke": Intent(
        aliases=("joke", "tell me a joke"),
        response="Why did the chatbot use a dictionary? To find the right response fast.",
    ),
}

EXIT_COMMANDS = {
    "bye",
    "exit",
    "goodbye",
    "quit",
    "stop",
    "end",
}


def sanitize_input(raw_input: str) -> str:
    """Normalize user input before matching rules."""
    lowered = raw_input.lower().strip()
    without_punctuation = re.sub(r"[^\w\s]", "", lowered)
    return re.sub(r"\s+", " ", without_punctuation)


def build_response_index(intents: dict[str, Intent]) -> dict[str, str]:
    response_index: dict[str, str] = {}

    for intent in intents.values():
        for alias in intent.aliases:
            response_index[sanitize_input(alias)] = intent.response

    return response_index


RESPONSES = build_response_index(INTENTS)


def get_reply(raw_input: str) -> ChatResult:
    clean_input = sanitize_input(raw_input)

    if not clean_input:
        return ChatResult("Please type a message before pressing Enter.", source="fallback")

    if clean_input in EXIT_COMMANDS:
        return ChatResult(EXIT_RESPONSE, should_exit=True, source="exit")

    response = RESPONSES.get(clean_input)
    if response is not None:
        return ChatResult(response, source="rule")

    return ChatResult(DEFAULT_FALLBACK, source="fallback")


def run_chat_loop() -> None:
    print("LogicBot is online. Type 'help' for commands or 'exit' to quit.")

    while True:
        try:
            raw_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print(f"\nBot: {EXIT_RESPONSE}")
            break

        result = get_reply(raw_input)
        print(f"Bot: {result.message}")

        if result.should_exit:
            break


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Rule-based AI chatbot.")
    parser.add_argument(
        "--once",
        help="Process one message and exit. Useful for demos and automated checks.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)

    if args.once is not None:
        result = get_reply(args.once)
        print(result.message)
        return 0

    run_chat_loop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
