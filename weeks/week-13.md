# Week 13: Break it, then fix it

**You finish with:** An automation that fails safely.

**Connect:** The automation from week 12.

## Watch

- [Beginner's Guide to Error Handling in n8n](https://www.youtube.com/watch?v=x6dJiPn4UsM), Michele Torti (14 min).
- [One n8n Workflow for Error Handling](https://www.youtube.com/watch?v=bTF3tACqPRU), Nate Herk (10 min, 2025, 55,000 views).

## Take a course

| Course | Time | What you get |
|---|---|---|
| [N8N102: APIs and Connected Workflows](https://learn.n8n.io/), n8n Academy. Finish N8N103 too for the full programme certificate | Not listed | **Free certificate** |
| [Engineer: Build AI systems that work reliably](https://learn.zapier.com/04-engineer-build-ai-systems-that-work-reliably-at-scale), Zapier Academy. Choose this if you use Zapier | 1.5 h | **Free certificate** |

One is enough. Do it inside your weekly hours, and keep the project first. Before you start, check that your own name is spelled correctly in your profile, because it may be printed on the certificate.

## Do

1. List ten ways it could go wrong.
2. Test five: missing data, a duplicate, a wrong date, no internet, an empty file.
3. Make every failure send you a clear message.
4. Make sure running it twice doesn't do the job twice.
5. Write a half-page guide: what to do when it stops.

## Prompt to adapt

```text
Here is my automation: [describe or paste]. Act as a tester who wants to break it. List ten realistic failures, starting with the most harmful. For each, tell me how to test it safely, what should happen, and the smallest fix.
```

Replace everything in [brackets]. [How to improve a prompt](../PROMPTING.md).

## Make it yours

| If you work in | Try |
|---|---|
| Finance | The same invoice arrives twice |
| Sales | A customer has two email addresses |
| Logistics | A delivery has no address |
| School | A parent's number is missing |

More ideas: [PROJECTS.md](../PROJECTS.md).

## Done when

All five bad inputs were caught, and you were told each time.

## Finished early? The harder version

Add a daily report of what ran, what failed and what it cost.

**Want to skip a task?** Type "skip". Claude explains the main idea, then moves on. **Already know this?** Type "I know this". Claude asks three questions and marks it done if you pass.

---

[Previous](week-12.md) · [All weeks](../README.md) · [Next](week-14.md)
