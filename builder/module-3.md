# Builder 3: Make it accurate, and prove it

**You finish with:** A test set, a score before and after each change, and a short report.

**Time:** about 20 hours.

## Watch

- [The Most Important Skill for AI Engineers: Evals Explained](https://www.youtube.com/watch?v=MltkRz94SWA), Aish Reganti (18 min, 2026, 276,000 views).
- [AI Eval Concepts Explained in 15 Minutes](https://www.youtube.com/watch?v=3rlYBCDK0K4), Hamel Husain (14 min, 2026, 68,000 views).
- [Context Engineering: 4 Failure Modes to Avoid](https://www.youtube.com/watch?v=BwXremQ-i6I), IBM Technology (10 min, 2026, 408,000 views).
- [Start with PromptFoo in under 10 min](https://www.youtube.com/watch?v=7Z6_7XkXwj0), Jason Koo (9 min, 2025, 23,000 views).

Tools change quickly. When a video and the official guide disagree, follow the guide.

## Do

1. Write 50 questions with the right answer and the right source. Include ten it can't answer.
2. Score the search and the answer separately. They fail for different reasons.
3. Read 20 wrong answers. Group them by cause and fix the biggest group first.
4. Try exact-word search together with embeddings. Keep it only if the score goes up.
5. Put the tests in promptfoo or a simple script, so they run after every change.
6. If an AI marks the answers, mark 20 yourself and compare.

## Prompt to adapt

```text
Here are my app, my 50 test questions and the results: [paste]. Group the failures by cause: wrong piece found, right piece but wrong answer, or should have said "I don't know". Suggest one change for the biggest group. Tell me what score would prove it worked before we change anything.
```

## Make it yours

Use the "take it further" project for your sector in [ROUTES.md](../ROUTES.md).

## Done when

You can show the score before and after, and name what it still gets wrong.

**Already know this?** Type "I know this" and answer three questions.

---

[Previous](module-2.md) · [Builder track](README.md) · [Next](module-4.md)
