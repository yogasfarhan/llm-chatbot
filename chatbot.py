#!/usr/bin/env python3
"""llm-chatbot: a small command-line chatbot.

Two modes:
  * Demo mode (--demo): runs fully offline with a tiny rule-based responder.
    No API key or network needed. Replies are clearly labelled as demo replies.
  * API mode (default): talks to an OpenAI-compatible chat API. The API key
    is read from the OPENAI_API_KEY environment variable, never from a file
    or from source code. Point at another compatible endpoint with
    OPENAI_BASE_URL.

Examples:
    python chatbot.py --demo
    OPENAI_API_KEY=sk-... python chatbot.py
    OPENAI_API_KEY=sk-... python chatbot.py --model gpt-4o-mini --system "You are a concise assistant."
"""

import argparse
import os
import sys


def demo_reply(user_input: str) -> str:
    """Tiny offline responder used in demo mode. No AI involved."""
    text = user_input.lower().strip()
    if any(word in text for word in ("hello", "hi", "hey", "hallo")):
        return ("[demo] Hello! I am running in demo mode, so my replies come "
                "from a small set of built-in rules, not from a language model.")
    if "help" in text:
        return ("[demo] I can chat about this project. Try asking what demo mode "
                "is, or type 'quit' to exit. For real answers, run without "
                "--demo and set OPENAI_API_KEY.")
    if "demo" in text:
        return ("[demo] Demo mode is the offline fallback of this chatbot. "
                "It needs no API key and no network, so anyone can try the "
                "interface. The real mode calls an LLM API instead.")
    if "who are you" in text or "your name" in text:
        return "[demo] I am llm-chatbot, a small portfolio sample project."
    if "thank" in text:
        return "[demo] You are welcome!"
    return ("[demo] I do not have a built-in answer for that. In API mode I "
            "would ask a language model instead.")


def run_demo() -> None:
    print("llm-chatbot (demo mode, offline). Type 'quit' to exit.")
    while True:
        try:
            user_input = input("you: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            return
        if not user_input:
            continue
        print("bot:", demo_reply(user_input))


def run_api(model: str, system_prompt: str) -> None:
    try:
        from openai import OpenAI
    except ImportError:
        print("The 'openai' package is not installed. Run: pip install -r requirements.txt",
              file=sys.stderr)
        sys.exit(1)

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY is not set. Run with --demo for the offline mode,",
              file=sys.stderr)
        print("or export OPENAI_API_KEY first.", file=sys.stderr)
        sys.exit(1)

    client = OpenAI()
    messages = [{"role": "system", "content": system_prompt}]
    print(f"llm-chatbot (API mode, model: {model}). Type 'quit' to exit.")
    while True:
        try:
            user_input = input("you: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            return
        if not user_input:
            continue
        messages.append({"role": "user", "content": user_input})
        response = client.chat.completions.create(model=model, messages=messages)
        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})
        print("bot:", reply)


def main() -> None:
    parser = argparse.ArgumentParser(description="Small LLM chatbot CLI.")
    parser.add_argument("--demo", action="store_true",
                        help="Run offline demo mode (no API key needed).")
    parser.add_argument("--model", default="gpt-4o-mini",
                        help="Model to use in API mode (default: gpt-4o-mini).")
    parser.add_argument("--system", default="You are a helpful assistant.",
                        help="System prompt used in API mode.")
    args = parser.parse_args()

    if args.demo or not os.environ.get("OPENAI_API_KEY"):
        if not args.demo:
            print("No OPENAI_API_KEY found, falling back to demo mode.",
                  file=sys.stderr)
        run_demo()
    else:
        run_api(args.model, args.system)


if __name__ == "__main__":
    main()
