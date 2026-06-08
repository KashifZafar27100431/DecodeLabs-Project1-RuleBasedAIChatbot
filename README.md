# Project 1: Rule-Based AI Chatbot

This project implements the DecodeLabs Project 1 PDF requirements:

- Continuous `while` input loop
- Input sanitization for case, whitespace, and punctuation
- If/else decision-making logic
- Dictionary-backed knowledge base with 5+ intents
- Greeting handling
- Clean exit commands
- Default fallback for unknown inputs
- No API keys, paid services, or third-party Python packages

## Run

```bash
python3 chatbot.py
```

Try these inputs:

```text
hello
WHAT IS AI?
project
thanks
unknown question
exit
```

For a one-message check:

```bash
python3 chatbot.py --once "  HELLO!!  "
```

## Test

```bash
python3 -m unittest discover -s tests -v
```
