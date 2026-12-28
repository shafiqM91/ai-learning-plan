# Builder 1: Python, APIs and how AI models work

**You finish with:** A small program that sends text to an AI model and gets clean, checked data back.

**Time:** about 20 hours.

## Watch

- [Large Language Models explained briefly](https://www.youtube.com/watch?v=LPZh9BOjkQs), 3Blue1Brown (8 min, 2024, 9.2 million views).
- [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g), Andrej Karpathy (60 min, 2023, 4.6 million views). A clear talk, a little old now.
- [Python for Beginners in 1 Hour](https://www.youtube.com/watch?v=kqtD5dpn9C8), Programming with Mosh (60 min, 26.3 million views).
- [Pydantic Tutorial](https://www.youtube.com/watch?v=XIdQ6gO3Anc), pixegami (11 min, 2023, 537,000 views). An older video. Check the code against the current guide.
- [Python FastAPI Tutorial in 15 Minutes](https://www.youtube.com/watch?v=iWS9ogMPOI0), pixegami (15 min, 2023, 674,000 views). You need this from module 2.

Tools change quickly. When a video and the official guide disagree, follow the guide.

## Do

1. Watch the short video on language models. In your own words, explain a token and a context window.
2. Do the one-hour Python lesson. Type the code yourself, don't paste it.
3. Create an API key on your AI provider's own site. Set the lowest spending limit you can.
4. Save the key in a file called `.env`, and add `.env` to `.gitignore` before your first commit.
5. Ask the model to turn one messy message into four fields: name, item, quantity and date.
6. Check the answer with Pydantic. If a field is missing, ask once more, then stop and say what failed.
7. Run it on 20 messages. Count how many are right.

## Prompt to adapt

```text
Teach me to call [AI provider] from Python with no framework. One small step at a time, and wait for me to run each one. Read the current official documentation first and tell me which page you used. The program must turn a message into these fields: [fields], check them with Pydantic, retry once, and stop with a clear error. Never print or save my key in the code.
```

## Make it yours

Use the "take it further" project for your sector in [ROUTES.md](../ROUTES.md).

## Done when

It handles 18 of 20 messages, and says so clearly when it can't.

**Already know this?** Type "I know this" and answer three questions.

---

[Builder track](README.md) · [Next](module-2.md)
