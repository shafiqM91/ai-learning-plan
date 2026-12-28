# Is it worth it? Six questions before you pay for AI

**You finish with:** a one-page yes or no that a manager can check.

**Time:** about 1 hour. You need a tool you've tried on real work, or the example below.

Testing AI properly is called **evals**, short for evaluations. You don't need to write code to use them. You need to ask good questions and know what a good answer looks like.

## The six questions

| Ask | What a good answer has |
|---|---|
| 1. What work does it really take away? | Minutes per task, timed by hand before and after |
| 2. Would a cheaper model do? | The same 50 tasks given to both, and both scores |
| 3. Can we see what it did, and what must it never do? | A log, and a short written "never" list |
| 4. Who checks the checker? | A person marked at least 20 results themselves |
| 5. Did last month's fix stay fixed? | Old mistakes are kept as tests and run again |
| 6. After all costs, is it worth it? | One number, including checking time and mistakes |

## Worked example

An invented company gets 400 customer messages a month. Someone reads each one and sends it to the right team. An hour of their time costs $5.

| | How to work it out | A month |
|---|---|---|
| **By hand** | 400 x 4 minutes = 26.7 hours x $5 | **$133.33** |
| Checking AI's work | 400 x 1 minute = 6.7 hours x $5 | $33.33 |
| AI use | 400 x $0.02 | $8.00 |
| The tool | | $20.00 |
| Fixing the 10% it gets wrong | 40 x 4 minutes = 2.7 hours x $5 | $13.33 |
| **With AI** | | **$74.67** |
| **Saving** | | **$58.67** |

Now the question most people forget. Suppose a missed mistake costs $15, because a customer leaves or needs a refund. **Four missed mistakes a month wipe out the whole saving** ($60).

So the checking step matters more than the AI. If someone says "let's stop checking, it's usually right", ask how many mistakes they expect to miss.

**Try it:** a cheaper model costs $0.002 a message but gets 18% wrong. Everything else stays the same. Is it better?

<details><summary>Answer</summary>

Checking $33.33 + AI $0.80 + tool $20.00 + fixing 72 messages $24.00 = **$78.13**. The cheaper model costs $3.46 more a month, because people fix its mistakes.

</details>

## Do it with your own work

1. Pick one task. Time ten of them by hand.
2. Let AI do the same ten. Time the checking and count the mistakes.
3. Fill in the table with your numbers. Mark each one measured, estimated or unknown.
4. Work out how many missed mistakes would cancel the saving.
5. Decide: use it, change it or stop. Write the reason in one sentence.

```text
Help me decide whether AI is worth it for [task]. Ask me for one number at a time: how many a month, minutes by hand, minutes to check, hourly cost, AI cost, mistakes found, and what a missed mistake costs. Mark each number measured, estimated or unknown. Show the sums. Then tell me how many missed mistakes would cancel the saving, and what would change your answer. Don't invent any figure.
```

## Done when

Someone who doubts AI can check every number, and you'd be comfortable saying "no" if that's the answer.

The idea of teaching evals to business people as a set of questions came from a post by Shen Sean Chen on X. The example and numbers here are mine.
