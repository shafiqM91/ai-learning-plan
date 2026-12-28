# Builder 4: An agent that survives real use

**You finish with:** An agent that takes one useful action, inside limits you can explain.

**Time:** about 20 hours.

## Watch

- [Learn MCP (Model Context Protocol)](https://www.youtube.com/watch?v=GuTcle5edjk), NetworkChuck (39 min, 2025, 1.9 million views). Lively and long. Watch the first half for the idea.
- [OWASP's Top 10 Ways to Attack LLMs](https://www.youtube.com/watch?v=gUNXZMcd2jU), IBM Technology (25 min, 2026, 409,000 views).
- [10 min Walkthrough of Langfuse](https://www.youtube.com/watch?v=2E8iTvGo9Hs), Langfuse (10 min, 2024, 76,000 views). Made by the company behind the tool.

Tools change quickly. When a video and the official guide disagree, follow the guide.

## Do

1. Choose one action with low risk, such as saving a draft or updating a test sheet.
2. Give it two or three tools at most. Write down what each one may never do.
3. Add four limits: number of steps, spending, retries and time.
4. Ask a person to approve anything that sends, pays, deletes or publishes.
5. Record every step it takes and what it cost. Langfuse can do this.
6. Attack it: hide "ignore your rules" inside a document it reads. Fix it and test again.

## Prompt to adapt

```text
Review my agent before real people use it: [describe it, its tools and its limits]. Act as an attacker, then as the person paying the bill. List the ten most harmful things that could happen, how to test each one safely, and the smallest fix. Tell me honestly if a simple automation would be safer.
```

## Make it yours

Use the "take it further" project for your sector in [ROUTES.md](../ROUTES.md).

## Done when

Ten attacks tried, every failure written down, and no action happens without the right approval.

**Already know this?** Type "I know this" and answer three questions.

---

[Previous](module-3.md) · [Builder track](README.md) · [Next](module-5.md)
