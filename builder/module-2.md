# Builder 2: An app that answers from your documents

**You finish with:** A working app that finds the right paragraph, answers from it and shows the source.

**Time:** about 20 hours.

## Watch

- [How to Build RAG From Scratch in 50 Lines of Python](https://www.youtube.com/watch?v=f9uAG3AQGWM), Tech With Tim (27 min, 2026, 148,000 views).
- [Build high-performance RAG using just PostgreSQL](https://www.youtube.com/watch?v=hAdEuDBN57g), Dave Ebbelaar (36 min, 2024, 89,000 views).

Tools change quickly. When a video and the official guide disagree, follow the guide.

## Do

1. Do [Ask my notes](../practice/ask-my-notes/README.md) first. You'll build the search by hand and see why it fails.
2. Choose 20 to 50 pages you may use. Cut them into short pieces that make sense alone.
3. Turn each piece into numbers, called embeddings, and store them in Postgres with pgvector.
4. For each question, fetch the best four pieces and give only those to the model.
5. Make it quote the source, and say "I don't know" when the pieces don't contain the answer.
6. Put a simple web page on it. Draw the parts in one diagram.

## Prompt to adapt

```text
Help me build a question-and-answer app over [documents] using FastAPI, Postgres with pgvector and [AI provider]. No large framework. Explain each part before you write it: cutting, storing, searching, answering. Show me the pieces it found for every answer, so I can see whether the search or the model was wrong.
```

## Make it yours

Use the "take it further" project for your sector in [ROUTES.md](../ROUTES.md).

## Done when

Someone else asks ten questions and can check every answer against its source.

**Already know this?** Type "I know this" and answer three questions.

---

[Previous](module-1.md) · [Builder track](README.md) · [Next](module-3.md)
