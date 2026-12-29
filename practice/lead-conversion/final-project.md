# Final project: 45,000 real sales calls

**You finish with:** a model tested on real calls, a hot, warm and cold list, and one page that says honestly whether it helps.

**Time:** about 3 hours. Do lessons 1 to 6 first.

**The data:** a Portuguese bank phoned people to sell them a savings product. Each row is one person, with a yes or no at the end. Names were removed. Source: [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) by S. Moro, P. Rita and P. Cortez, UCI, free to use with credit ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)).

## 1. Watch someone do it with AI (25 min)

Watch [Building Machine Learning Models with No Coding Experience](https://www.youtube.com/watch?v=EnYAoP05_xM&t=384s) by Scott Duncan, from 6:24 to 29:53. He uses Claude Code to build four models, including logistic regression, and says he wrote no code.

His data is about faults in a factory, not sales. Watch **how he works**: what he asks for, how he checks the results, and what he does when something goes wrong.

## 2. Learn the idea properly (45 min)

1. Watch Google's [Logistic Regression](https://www.youtube.com/watch?v=72AHKztZN44) (3 min).
2. Do Google's free [logistic regression module](https://developers.google.com/machine-learning/crash-course/logistic-regression) (35 min). If a formula loses you, ask Claude: "Explain this using a sales lead, with no algebra."

## 3. Get the data

1. Open the [Bank Marketing page](https://archive.ics.uci.edu/dataset/222/bank+marketing) and click **Download**. It's about 1 MB.
2. Unzip it. There are more zip files inside. Unzip `bank.zip` too.
3. You need `bank-full.csv`. Its columns are separated by semicolons, so it may look squashed into one column in a spreadsheet. That's fine, because Claude can read it.

## 4. Decide before you build

For each column, ask: **"Would I know this before I make the call?"** and **"Is it fair to use?"** Write your answers first, then look.

| Column | Use it? | Why |
|---|---|---|
| duration (how long the call lasted) | **No** | You only know it after the call. This is leakage, as in lesson 5 |
| age, marital, job, education | **No** | Facts about the person that can lead to unfair treatment |
| balance, default, housing, loan | **No** | Private money details. A bank may hold them, but most sales teams shouldn't |
| poutcome (did they say yes last time?) | Yes | Known before the call |
| previous (calls before this campaign) | Yes | Known before the call |
| contact (mobile, landline or unknown) | Yes | Known before the call |
| month | Test it | Known before the call, but this year's good month may not be next year's. You'll try the model with it and without it |
| day, campaign, pdays | Not this time | Left out to keep the first model simple |

## 5. Build and test it

In Claude Code, open the folder with `bank-full.csv`. In a Claude chat, attach the file with **+**. Paste this:

```text
bank-full.csv holds real sales calls, separated by semicolons, in date order. "y" says whether the person bought.
I don't write code. Explain each step in one plain sentence.
1. Tell me how many rows there are and what share said yes.
2. Learn from the first 80% of rows. Keep the last 20% for marking. Don't mix them, because we want to predict later calls from earlier ones.
3. Build a logistic regression using only poutcome, previous, contact and month.
4. Build a decision tree with the same columns.
5. Mark both on the last 20%, beside a simple guess that gives everyone the past average. Show the average squared miss.
6. If we could only call 1,000 of those people, how many sales are in each model's best 1,000, and how many from 1,000 at random?
7. Check whether the share who say yes is the same in both parts. If it changed, tell me what that means for the predicted chances.
Tell me plainly if a model is no better than the simple guess.
```

Write down the results. Then paste this:

```text
Now build both models again without month, and mark them on the same last 20%.
1. Show the average squared miss and the sales in the best 1,000 calls, with month and without it.
2. In the first model, take everyone it gave a chance of 60% or more. What share of them really bought?
3. Compare both with one plain rule: call people who said yes last time (poutcome is success) first.
Tell me which one you would use, and why.
```

Decide which one you would use before you open the answers.

<details>
<summary>Check your answers</summary>

Your numbers may differ a little, because tools build these models in slightly different ways.

- **Rows:** 45,211, and 11.7% said yes.
- **The two parts are very different.** In the first 80%, 6.7% said yes. In the last 20%, 31.6% did. The file doesn't say why.

| On the last 9,043 people | Average squared miss | Sales in the best 1,000 calls |
|---|---|---|
| 1,000 at random, or the simple guess | 0.278 | about 316 |
| Logistic regression, with month | 0.238 | about 535 |
| Decision tree, with month | 0.25 to 0.27 | about 475 to 485 |
| Logistic regression, **without** month | 0.237 | about 690 |
| Decision tree, **without** month | 0.242 | about 690 |
| Plain rule: said yes last time | not a chance, so no miss | about 695 |

**What this teaches**

1. **More facts can make a model worse.** Taking month out found about 155 more sales. In the first part, October calls sold 61% of the time and March 48%, so the model learned to love those months. In the last part most other months sold well too.
2. **A model can be sure and wrong.** The people it gave 60% or more had an average predicted chance of 76%. About 50% bought.
3. **A good order isn't the same as a right chance.** Without month, the highest chance the model gave anyone was about 35%, yet about 69% of its top 1,000 bought. Use it to choose who to call, not to forecast sales. Teach it again with newer calls before you trust the percentages.
4. **One plain rule did as well as both models.** Nearly all the value was in one fact: they said yes before. If a rule works as well, use the rule. Finding that out is a good result.

</details>

**Which model should you choose?**

| Model | How it works | Choose it when |
|---|---|---|
| Logistic regression | Adds up a weight for each fact | You need to explain every score |
| Decision tree, or many trees (random forest) | Asks a chain of yes or no questions | Facts matter in combination |
| Boosting, such as XGBoost | Each small tree fixes the last one's mistakes | You have a lot of data, and testing shows it wins |

Start with the one you can explain. Change only if another wins clearly on the last 20%.

## 6. Turn it into hot, warm and cold

Many guides say "hot is 75 or more". Don't copy a number. When few people buy, almost nobody may reach 75. Start from how many calls your team can make:

| Group | Rule | What happens |
|---|---|---|
| Hot | The top leads you have time to call today | A person calls |
| Warm | The next group, about three times as many | A follow-up message that a person approves |
| Cold | Everyone else | No calls, except a few picked at random to check the model |

Ask Claude to show how many people in each group really bought. If warm beats hot, something is wrong.

<details>
<summary>Check your answers</summary>

Using the logistic regression without month, on the last 9,043 people:

| Group | People | Bought | Share |
|---|---|---|---|
| Hot | 1,000 | about 690 | 69% |
| Warm | 3,000 | about 970 | 32% |
| Cold | 5,043 | about 1,195 | 24% |

The order is right. But nobody scored 75, so a "hot is 75 or more" rule would have left the hot list empty. Cold people still bought 24% of the time, so don't throw them away.

</details>

## 7. Two kinds of AI lead scoring

Watch [I Built an AI Agent That Instantly Researches and Qualifies Leads](https://www.youtube.com/watch?v=tbsotEYWJ1E) by Michele Torti (14 min). It uses n8n and paid tools, so watch only. You don't need his template.

| | Regression model | AI agent, as in the video |
|---|---|---|
| Score comes from | What past leads really did | An AI's judgement against rules you write |
| Needs | Hundreds of finished leads | A clear description of a good customer |
| 70 means | About 70 in 100 should buy, if it tests well | A strong match to your rules. **It isn't a 70% chance** |
| Good for | A business with history | A new business with little history |

You can start with the agent, record every result, and build the regression when you have enough.

## Done when

- [ ] You can say why call length must stay out
- [ ] Both models were marked on later calls they had never seen
- [ ] You compared them with a simple guess and with calling at random
- [ ] You tested the model with month and without it, and can say what changed
- [ ] You compared the models with one plain rule
- [ ] Your hot, warm and cold groups are based on how many calls you can make
- [ ] You can explain why an AI agent's 70 isn't a 70% chance
- [ ] You wrote one page: the question, what you left out and why, the results, and where it goes wrong. Credit the data and its authors

[Back to the lessons](README.md)
