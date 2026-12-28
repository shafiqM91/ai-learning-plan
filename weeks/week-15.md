# Week 15: Your first agent

**You finish with:** An agent that answers questions from your own information.

**Connect:** One source of information, such as a price list. Read-only.

## Watch

- [AI Agents, Clearly Explained](https://www.youtube.com/watch?v=FwOTs4UxQS4), Jeff Su (10 min, 2025, 6.1 million views). Start here.
- [n8n Quick Start: Build Your First AI Agent](https://www.youtube.com/watch?v=GuaKeDS6UKU), n8n (21 min, 2026, 568,000 views).
- [Demo to Production: a Real Agentic AI System](https://www.youtube.com/watch?v=ZIAzZtKWmbI), Applied with AI (23 min, 2026, 830,000 views). Extra, more technical. Watch it to see the parts, not to copy the code.

## Take a course

| Course | Time | What you get |
|---|---|---|
| [AI201: Introduction to Agents](https://learn.n8n.io/), n8n Academy. Certificate and badge | Not listed | **Free certificate** |
| [Delegate: Let AI take action in your apps](https://learn.zapier.com/02-delegate-let-ai-take-action-in-your-apps), Zapier Academy. Explains MCP simply | 25 min | **Free certificate** |

One is enough. Do it inside your weekly hours, and keep the project first. Before you start, check that your own name is spelled correctly in your profile, because it may be printed on the certificate.

## Do

1. Ask first: would a simple automation do? If so, use that.
2. Choose one source with 20 to 50 facts.
3. Make the agent show where each answer came from.
4. Give it permission to say 'I don't know'.
5. Add a rule for when to pass the question to a person.

## Prompt to adapt

```text
Help me build an agent for [who] that answers questions using only [source]. It must quote where each answer came from, say 'I don't know' when the answer isn't there, and pass [these cases] to a person. First, tell me honestly whether I need an agent or a simpler tool.
```

Replace everything in [brackets]. [How to improve a prompt](../PROMPTING.md).

## Make it yours

| If you work in | Try |
|---|---|
| Shop | Prices and stock |
| Farmers | Growing advice from an official guide |
| HR | Leave and benefits policy |
| Tourism | Routes, prices and opening hours |

More ideas: [PROJECTS.md](../PROJECTS.md).

## Done when

It says 'I don't know' instead of guessing.

## Finished early? The harder version

Give the agent one safe action, such as saving a draft, and log everything it does.

**Want to skip a task?** Type "skip". Claude explains the main idea, then moves on. **Already know this?** Type "I know this". Claude asks three questions and marks it done if you pass.

---

[Previous](week-14.md) · [All weeks](../README.md) · [Next](week-16.md)
