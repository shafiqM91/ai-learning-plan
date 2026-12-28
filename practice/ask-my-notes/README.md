# Ask my notes: how AI finds the right page

**You finish with:** a small program that finds the answer in a staff handbook, and a score that proves how well it works.

**Time:** about 2 hours. **Cost:** nothing. It works offline and needs no AI account. The bakery is invented.

**Why it matters:** when an assistant answers from a company's documents, it first has to find the right paragraph. If it finds the wrong one, the best AI model in the world gives a wrong answer. This is the first half of what people call RAG, short for retrieval-augmented generation.

## Level 1. By hand (15 minutes)

1. Open [notes.md](notes.md). It has ten sections.
2. Open [questions.csv](questions.csv). Cover the second column.
3. For each question, write down the section that answers it. Two questions have no answer in the notes.
4. Compare with the second column. You now know what "right" looks like.

## Level 2. Let the program try (15 minutes)

1. Install Python from [python.org](https://www.python.org/downloads/) if you don't have it, or ask Claude to check for you.
2. Open the `ask-my-notes` folder in Claude Code and type: "Run `python ask.py test` and show me the result."
3. You should see **7 of 12 right**.
4. Look at the ones marked WRONG. Before you read on, guess why each one failed.

| Question it got wrong | Why |
|---|---|
| "Who owns the bakery?" | It matched on "the". Common words fool it |
| "The electricity is off" | The notes say "power". It doesn't know they mean the same |
| "Can I pay with my phone?" | The notes say "mobile money" |

## Level 3. Improve it, one change at a time (45 minutes)

Open `ask.py`. Change only the line shown, save, then run the test again.

**Change 1.** Ignore common words. Replace `IGNORE = set()` with:

```python
IGNORE = set("a the is are do you i my me to for of in on it we if with what how who can when was get and or be not at someone want place much time here less off sell sold".split())
```

You should see **8 of 12 right**.

**Change 2.** Teach it words that mean the same. Replace `SAME = {}` with:

```python
SAME = {"holiday": "leave", "electricity": "power", "phone": "mobile", "squashed": "broken", "allergy": "allergies", "cancel": "cancels", "old": "yesterday"}
```

You should see **11 of 12 right**.

**The one that still fails** is "My cake was squashed when it got here". It now matches "broken", but the word "cake" pulls harder the other way. You could keep adding rules forever. This is why AI search exists: it compares meaning, so "squashed" and "broken" sit close together without a list.

## Level 4. Don't fool yourself (45 minutes)

You fixed the program while looking at the questions, so 11 of 12 is too kind.

1. Write six new questions, the way a real customer would say them. Add them to `questions.csv` with the right section.
2. Run the test **once**. That second score is the honest one.
3. Write one sentence: "It scored __ on the questions I used to build it, and __ on new ones."
4. Swap in your own notes and questions. Leave out private details.

**If it shows an error:** check that each question is on its own line, with one comma before the section name. A question that contains a comma needs quotation marks around it.

## Prompt to go further

```text
Here is my small search program and its test results: [paste]. Explain in simple words how embeddings would fix the failures that are left. Then help me add them as a second way to search, keep the old way, and compare both on the same questions. Tell me if the old way is good enough for my notes.
```

## Done when

You can explain to a friend why a clever assistant still gives a wrong answer when it reads the wrong page.

Next: [builder module 2](../../builder/module-2.md), where you add the AI model.
