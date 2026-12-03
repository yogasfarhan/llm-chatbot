# llm-chatbot

A small command-line chatbot. This is a portfolio sample project that shows
how a CLI chat loop, an LLM API client, and a no-key offline fallback fit
together. It is not a product and it has no users, clients, or usage numbers.

## Modes

- **Demo mode** (`--demo`): runs fully offline with a tiny rule-based
  responder. No API key and no network needed, so anyone can try the
  interface immediately.
- **API mode** (default): talks to an OpenAI-compatible chat API. The key is
  read from the `OPENAI_API_KEY` environment variable. It is never hardcoded
  and never written to a file. Point at another compatible endpoint with
  `OPENAI_BASE_URL`.

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
# Offline demo, no key needed
python chatbot.py --demo

# Real API mode (key from the environment)
export OPENAI_API_KEY=sk-your-key-here
python chatbot.py
python chatbot.py --model gpt-4o-mini --system "You are a concise assistant."
```

Type `quit` to exit. If `OPENAI_API_KEY` is not set, the program falls back
to demo mode automatically.

## Example session (demo mode)

```
$ python chatbot.py --demo
llm-chatbot (demo mode, offline). Type 'quit' to exit.
you: hello
bot: [demo] Hello! I am running in demo mode, so my replies come from a small set of built-in rules, not from a language model.
you: quit
Goodbye!
```

## Project layout

- `chatbot.py` — the whole chatbot (argument parsing, demo responder, API client)
- `requirements.txt` — the only dependency is the `openai` package

## Notes

Demo replies are always prefixed with `[demo]` so they are never mistaken
for model output.
