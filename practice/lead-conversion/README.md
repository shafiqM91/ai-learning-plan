# Which leads will buy? Predict it, then check yourself

**You finish with:** a call list that puts the best leads first, and proof of how often it's right.

**Time:** about 12 hours in six lessons. All the leads here are invented. Don't use real customer names, phone numbers or your employer's data while you learn.

**The one idea:** in football, xG is the chance that a shot becomes a goal. A lead score is the chance that a lead becomes a sale. The maths is the same.

| Football | Sales |
|---|---|
| A shot | A lead |
| Goal or no goal | Sale or no sale |
| Distance, angle, header or foot | Where the lead came from, how fast you replied, whether you visited |
| xG of 0.30 | 30% chance of buying |
| Add up xG to get expected goals | Add up the chances to get expected sales |
| A great chance can be missed | A great lead can say no |

| Lesson | Level | Hours |
|---|---|---|
| 1. Read a probability | Idea | 2 |
| 2. Find the pattern | By hand | 2 |
| 3. Build the model | With AI | 2 |
| 4. Find out if it's any good | Checking | 2 |
| 5. Break it on purpose | Checking | 2 |
| 6. Turn it into a call list | Connected and automatic | 2 |

**Skip any task** and Claude still explains the idea. **Already know it?** Type "I know this" and answer three questions.

**The files:** [past-leads.csv](past-leads.csv) (600 finished leads), [later-leads.csv](later-leads.csv) (200 leads that came afterwards), [new-leads.csv](new-leads.csv) (12 leads still open) and [lead_model.py](lead_model.py) (a finished model to compare with yours).

## Lesson 1: read a probability (2 hours)

1. Watch [What is xG and why it matters](https://www.youtube.com/watch?v=XlQiZGJ-pkU), Premier League (6 min).
2. Answer these before you look below:
   - You have ten leads with a 30% chance each. How many sales should you expect?
   - A lead had an 86% chance and said no. Was the score wrong?
   - Your boss says, "It's 60%, so they will buy." What do you say?

**Answers**

- About three. It could easily be one or five.
- You can't tell from one lead. If you had 100 leads like it, about 14 would say no.
- "Six in ten leads like this buy. Four don't. Let's keep calling the others."

**Now learn the six ideas behind it**

3. Watch these parts of [Give Me 1 Hour, I'll Make Probability Click Forever](https://www.youtube.com/watch?v=H6pWY2VQ9xI) by Zachary Huang. It's about 33 minutes in total. The video uses marbles, cards and dice. The table shows the same idea in sales, using the 600 leads in `past-leads.csv`.

   | Watch | Idea | In sales |
   |---|---|---|
   | [1:17 to 5:14](https://www.youtube.com/watch?v=H6pWY2VQ9xI&t=77s) | **Event:** a group of outcomes you count | "Bought" is an event. 137 of 600 leads bought, so the chance is 23% |
   | [7:53 to 15:22](https://www.youtube.com/watch?v=H6pWY2VQ9xI&t=473s) | **And, or, not:** don't count anyone twice | 251 leads asked the price and 190 had a visit, but 88 did both. So 353 did one *or* the other, not 441 |
   | [22:29 to 27:00](https://www.youtube.com/watch?v=H6pWY2VQ9xI&t=1349s) | **Conditional:** a new fact changes the chance | Any lead: 23%. Once you know it's a referral: 47% |
   | [27:00 to 33:03](https://www.youtube.com/watch?v=H6pWY2VQ9xI&t=1620s) | **Connected or independent:** does one fact tell you about the other? | 41% buy with a visit and 15% without. They're connected, but that doesn't prove visits cause sales |
   | [36:16 to 38:31](https://www.youtube.com/watch?v=H6pWY2VQ9xI&t=2176s) | **Expected value:** chance times money | A 46% chance of $2,500 is worth $1,150. An 86% chance of $500 is worth $430 |
   | [46:27 to 55:10](https://www.youtube.com/watch?v=H6pWY2VQ9xI&t=2787s) | **Total probability and Bayes:** add up every route, and don't flip a chance around | See questions 1 and 3 below |

   Skip counting, continuous probability and recursion. You don't need them here.

4. Answer these. A calculator is fine:
   1. Next month you'll have 50 referrals (47% buy) and 200 cold calls (about 10% buy). How many sales should you expect? What's the overall chance?
   2. You call five cold leads. What's the chance that at least one buys? *Hint: first work out the chance that all five say no.*
   3. 60% of buyers had asked the price. A new lead asks the price. Is there a 60% chance they'll buy?

**Answers**

1. 50 × 0.47 is about 23, and 200 × 0.10 is 20. So about 43 sales from 250 leads, or 17%. Last time it was 23%. **Nobody sold any worse. The mix of leads changed.**
2. Each one has a 0.9 chance of saying no. 0.9 × 0.9 × 0.9 × 0.9 × 0.9 is about 0.59. So the chance of at least one sale is about 41%. This assumes one lead's answer doesn't affect another's.
3. No. **It's 33%.** 251 leads asked the price and only 82 of them bought. Plenty of people who don't buy ask the price too. "Buyers who asked" and "askers who bought" are different groups. It is an easy mistake to make in a sales report.

**Use it today:** add up the chances of every open lead. That's your sales forecast, and it's more honest than counting every lead as a sale.

## Lesson 2: find the pattern by hand (2 hours)

- **Goal:** know what the data says before AI touches it.

1. Go to [sheets.new](https://sheets.new). Click the title at the top left and type `Lead practice`.
2. Click **File > Import > Upload**. Choose `past-leads.csv`, then **Replace current sheet**, then **Import data**.
3. At the bottom left, double-click the tab name, type `past` and press Enter. **The formulas look for exactly this name. Any other name gives `#REF!`.**
4. Look at the columns:

   | Column | Meaning |
   |---|---|
   | C source | Where the lead came from |
   | D reply_hours | Hours before someone replied |
   | E asked_price | Did they ask for a price? |
   | F site_visit | Did someone visit them? |
   | G deal_value | What the sale would be worth, in dollars |
   | H contract_sent | Was a contract sent? **Leave this alone until lesson 5** |
   | I won | 1 is a sale, 0 is not |

5. Click **+** at the bottom left. Rename the new tab `rates`.
6. Fill one cell at a time:

   | Cell | Type this |
   |---|---|
   | A1 | `Source` |
   | B1 | `Leads` |
   | C1 | `Sales` |
   | D1 | `Chance` |
   | A2 | `Referral` |
   | A3 | `Website` |
   | A4 | `Event` |
   | A5 | `Cold call` |
   | B2 | `=COUNTIF(past!C:C, A2)` |
   | C2 | `=SUMIF(past!C:C, A2, past!I:I)` |
   | D2 | `=C2/B2` |

7. Select B2 to D2. Drag the small dot at the bottom right corner of D2 down to row 5.
8. Select D2 to D5 and click the **%** button above the sheet.
9. Compare:

   | Source | Leads | Sales | Chance |
   |---|---|---|---|
   | Referral | 107 | 50 | 47% |
   | Website | 199 | 51 | 26% |
   | Event | 94 | 17 | 18% |
   | Cold call | 200 | 19 | 10% |

   Over all 600 leads, 137 bought. That's 23%. **Remember 23%: it's the simple guess your model must beat.**

10. Now do the same for site visits. In A8 type `yes`, in A9 type `no`. In B8 type `=COUNTIF(past!F:F, A8)`, in C8 type `=SUMIF(past!F:F, A8, past!I:I)`, in D8 type `=C8/B8`. Drag down to row 9. You should see 41% with a visit and 15% without.

11. Check the flipped chance from lesson 1 yourself:

    | Cell | Type this | You should see |
    |---|---|---|
    | A12 | `Asked the price and bought` | |
    | B12 | `=COUNTIFS(past!E:E, "yes", past!I:I, 1)` | 82 |
    | A13 | `Of everyone who asked, how many bought?` | |
    | B13 | `=B12/COUNTIF(past!E:E, "yes")` | 0.33 |
    | A14 | `Of everyone who bought, how many asked?` | |
    | B14 | `=B12/SUM(past!I:I)` | 0.60 |

    The top number is the same. Only the group you divide by changes. **Use B13 to choose who to call.**

**Two warnings**

- **Small groups lie.** Only five event leads also had a fast reply, a price question and a visit. Three bought. "60%" from five leads means very little.
- **A pattern isn't a cause.** Visited leads buy more. Perhaps visits help, or perhaps salespeople only visit people who are already keen. This data can't tell you which.

## Lesson 3: build the model with AI (2 hours)

- **Goal:** one chance per lead, using everything you know at once.
- **Why not use the table?** A lead can be a referral, with a slow reply and a visit. You can't just add 47% and 41%. A model weighs them together.

**Which kind of regression?** Regression uses past cases to estimate something you don't know yet. The question decides the kind:

| Your question | Kind | Answer looks like |
|---|---|---|
| Will this lead buy? | Logistic regression | A chance, such as 46% |
| How much will they spend? | Linear regression | An amount, such as $1,150 |

You'll build the first kind. Then you'll try the second in step 7.

1. Watch [StatQuest: Logistic Regression](https://www.youtube.com/watch?v=yIYKR4sgzI8) (9 min). For a slower version, watch [Logistic Regression Simply Explained](https://www.youtube.com/watch?v=CuvIc8C3EDI), Super Data Science (18 min).
2. Watch [Building the First NWSL Expected Goals Model](https://www.youtube.com/watch?v=g_kkRxd1K9g), Dr Chad's Stats Classroom (5 min). A teacher builds an xG model for women's football from a spreadsheet. He uses probit, a close cousin of logistic regression. Look for these:

   | He says or asks | Ask the same in sales |
   |---|---|
   | A simple model beat the complicated ones he tried | Start simple. Only add more if it wins in lesson 4 |
   | Does pressure from a defender change the chance? | Does a slow reply change the chance? |
   | Which players took the best shots? | Which source brings the best leads? |
   | Collecting the data took far longer than the model | Record every lead properly from today, including the ones that say no |

3. Give Claude `past-leads.csv` and `later-leads.csv`. In Claude Code, open this folder. In a Claude chat, attach both with **+**.
4. Paste this:

   ```text
   Build a logistic regression that predicts "won" from past-leads.csv only.
   Use these columns: source, reply_hours (4 hours or less, or more), asked_price and site_visit.
   Do not use contract_sent, deal_value, month or lead_id.
   Do not look at later-leads.csv yet. I will use it to mark you.
   Show me the weights, and explain each one in one plain sentence.
   Then work out one lead step by step: a referral, replied to in 2 hours, asked the price, had a visit.
   I don't write code, so tell me what each step does.
   ```
5. Compare it with the finished model. In Claude Code, ask: "Run lead_model.py on past-leads.csv and later-leads.csv and show me the output." Your weights should be close to these:

   | Part | Weight | Plain meaning |
   |---|---|---|
   | Start | -3.31 | A cold call with nothing else going for it |
   | Referral | 1.95 | The strongest sign |
   | Site visit | 1.56 | |
   | Reply within 4 hours | 0.94 | |
   | Website | 0.91 | |
   | Asked the price | 0.65 | |
   | Event | 0.41 | The weakest sign |

6. Do one by hand, so it isn't magic. Harbour Cafe is a referral, had a reply in 2 hours, asked the price and had a visit:
   - Add the weights: -3.31 + 1.95 + 0.94 + 0.65 + 1.56 = **1.79**
   - Turn it into a chance. In any empty cell type `=1/(1+EXP(-1.79))`. You should see about **0.86, or 86%**.

7. Now try to predict an amount. Watch [An Introduction to Linear Regression Analysis](https://www.youtube.com/watch?v=zPG4NjIkCjc), statisticsfun (5 min), then paste this:

   ```text
   Build a linear regression that predicts deal_value from past-leads.csv, using source, reply_hours (4 hours or less, or more), asked_price and site_visit.
   Mark it on later-leads.csv. Compare its average miss in dollars with a simple guess that gives every lead the past average deal value.
   Tell me plainly whether it is better than the simple guess.
   ```

   It isn't better. The model misses by about $663 on average and the simple guess by about $662. These columns say almost nothing about deal size. **So don't predict it here: use the value from the quote.** Finding out that a model doesn't help is a real result.

## Lesson 4: find out if it's any good (2 hours)

- **Goal:** proof, using 200 leads the model has never seen.
- **Rule:** never mark a model on the data it learned from. That's like giving a student the exam answers.

1. Paste this:

   ```text
   Now mark your model on later-leads.csv. Do not change the model.
   Show me three things in plain words:
   1. The average squared miss for the model, and for a simple guess that gives every lead the past average.
   2. A table: when it said 0-10%, 10-25%, 25-50% and 50-100%, how many really bought?
   3. If I could only call 40 of these 200 leads, how many sales are in your best 40, and how many would I expect from 40 at random?
   If the model isn't better than the simple guess, say so.
   ```
2. Compare with the finished model:

   | Test | Simple guess | Model |
   |---|---|---|
   | Average miss (lower is better) | 0.169 | **0.129** |
   | Sales in 40 calls | about 9 | **22** |

   | Model said | Leads | It said, on average | Really bought |
   |---|---|---|---|
   | 0 to 10% | 70 | 6% | 9% |
   | 10 to 25% | 71 | 17% | 10% |
   | 25 to 50% | 34 | 35% | 38% |
   | 50 to 100% | 25 | 65% | 68% |

3. Write one honest sentence. For example: "It ranks leads well, but it's too hopeful about leads in the 10 to 25% group."

**Don't trust "accuracy" alone.** If you say "nobody will buy", you're right 78% of the time here and you never make a sale.

## Lesson 5: break it on purpose (2 hours)

- **Goal:** catch the mistake that fools experts.

1. Paste this:

   ```text
   Make a second model that also uses contract_sent. Learn from past-leads.csv, mark it on later-leads.csv, and compare it with the first model.
   Then mark it again, but set contract_sent to "no" for every later lead, because on the day we choose who to call, nobody has a contract yet.
   Explain what happened.
   ```
2. Compare:

   | Model | Average miss |
   |---|---|
   | Simple guess | 0.169 |
   | Your honest model | 0.129 |
   | With contract_sent, on paper | **0.045**, which looks amazing |
   | With contract_sent, in real use | **0.196**, worse than guessing |

   A contract is sent *because* the lead is buying. The model was reading the answer. This is called **leakage**.

3. For every column in your own data, ask: **"Would I know this on the day I choose who to call?"** If not, take it out.
4. Check these too:

   | Question | Why |
   |---|---|
   | Is it about people? Does it use age, gender, tribe, religion or area? | It can treat people unfairly, and may be illegal. Leave it out |
   | Is the data old? | Prices, products and teams change. Mark the model again every few months |
   | How many sales does it have to learn from? | With only a few dozen, stay with the table from lesson 2 |
   | Who gets ignored? | If you never call low scores, you never learn whether they were wrong. Call a few at random |

## Lesson 6: turn it into a call list (2 hours)

- **Goal:** new leads come in, the list sorts itself, and a person decides.

**Prediction and priority are two different jobs**

| Step | Question | Who or what answers |
|---|---|---|
| 1. Predict | What is likely to happen? | The regression: a 46% chance |
| 2. Score | What is this lead worth to us? | A rule you choose: chance × deal value = $1,150 |
| 3. Prioritise | Who do we call first, with the time we have? | You: sort by score, then check the list |

People often call all three "lead scoring". The chance itself can be the score, and some teams score with simple points and no regression at all. What matters is knowing which rule put a lead at the top.

The same predictions can give very different lists. Here are the 200 later leads again, with time for only 40 calls:

| Sort by | Sales | Money from those sales |
|---|---|---|
| Chance of buying | **about 21** | about $19,000 |
| Chance × deal value | 14 | **$24,200** |
| Biggest deal only | about 8 | about $17,000 |

The model didn't change. The goal did. Want more customers? Sort by chance. Want more money? Sort by chance × value. Ignoring the chance did worst on both.

**Before you go on, answer these:**

1. Lead A has a 70% chance and is worth $200. Lead B has a 20% chance and is worth $1,200. Who do you call first?
2. A lead has a 90% chance of buying and has already told you they'll sign on Friday. Should they be top of your call list?

**Answers**

1. It depends on the goal. For the most sales, A. For the most money, B: $240 against $140.
2. Probably not. They're likely to buy anyway, so a call may change little. The model estimates who will buy, not who will buy *because you called*.

**Set it up**

1. In your `Lead practice` sheet, click **File > Import > Upload**. Choose `new-leads.csv`, then **Insert new sheet(s)**, then **Import data**.
2. Double-click the new tab's name and type `new`. The formulas need this name.
3. In G1 type `chance`. In H1 type `expected`.
4. Click G2 and paste this:

   ```text
   =1/(1+EXP(-(-3.31+1.95*(B2="Referral")+0.91*(B2="Website")+0.41*(B2="Event")+0.94*(C2<=4)+0.65*(D2="yes")+1.56*(E2="yes"))))
   ```
5. Click H2 and type `=G2*F2`. This is the chance times the value of the deal.
6. Select G2 and H2. Drag the small dot down to row 13.
7. Check G2, Harbour Cafe. It should be about 0.86.

**Make the list**

8. Click **+** at the bottom left and name the tab `call list`.
9. Click A1 and paste this. It's the safety check:

   ```text
   =IF(SUMPRODUCT((new!A2:A200<>"")*(ISNA(MATCH(new!B2:B200,{"Referral","Website","Event","Cold call"},0))+(1-ISNUMBER(new!C2:C200))))>0,"STOPPED: a source is misspelled or a reply time is missing","Ready for a person to check")
   ```
10. In A3 type `lead`, B3 `source`, C3 `reply_hours`, D3 `asked_price`, E3 `site_visit`, F3 `deal_value`, G3 `chance`, H3 `expected`.
11. Click A4 and paste this:

    ```text
    =IF(LEFT(A1,4)="STOP","",SORT(FILTER(new!A2:H200,new!A2:A200<>""),8,FALSE))
    ```
    **In Excel,** change `FALSE` to `-1`.
12. The top three should be Hilltop Farm, Harbour Cafe and River Market.

**Look at what changed.** Harbour Cafe has the best chance (86%), but Hilltop Farm comes first. Its chance is only 46%, but the deal is worth $2,500, so on average it's worth $1,150. Sort by column 7 instead of 8 if every deal is worth about the same.

**Test the safety check**

13. In `new`, delete C5. The list should empty and A1 should say STOPPED. Without the check, an empty reply time would count as zero hours, a fast reply, and that lead would jump up the list.
14. Press Ctrl+Z, or Cmd+Z on a Mac, to put it back.

**Connect Claude** (setup steps: [SETUP.md](../../SETUP.md#example-google-sheets))

```text
Read only. Open the Google Sheet at [link], tab "call list".
If A1 says STOPPED, tell me why and stop there.
Otherwise take the top five leads. For each one, write one line on why it scored high, and one opening question I could ask.
Don't promise prices, dates or discounts. Don't send anything. I decide who gets called.
```

**What runs by itself:** add a lead in `new`, drag G and H down one row, and the list sorts again. The formulas use no AI, so they cost nothing and give the same answer every time.

## Use your own work

Get permission first. Remove names, phone numbers and emails before AI sees the file.

```text
I want to predict [which leads buy, which customers pay late, which donors give again]. Interview me one question at a time.
Find out: what counts as a yes, how many finished cases I have and how many were a yes, which columns I have, and which of those I would really know on the day I decide.
Tell me honestly if I have too little data, and what to do by hand until I have more.
Then plan the same six steps: read it, rates by hand, model, mark it on later cases, look for leakage, and a list that a person approves.
```

**More practice with real outcomes:** the [Bank Marketing data](https://archive.ics.uci.edu/dataset/222/bank+marketing) from UCI holds real, anonymous sales calls and whether each person said yes (free to use with credit, CC BY 4.0). Find the leaking column. *Hint: when do you know how long a call lasted?*

## Done when

- [ ] You can explain a 30% lead to someone who has never heard of probability
- [ ] You can explain why "60% of buyers asked the price" doesn't mean "60% of people who ask will buy"
- [ ] Your `rates` table matches the one in lesson 2
- [ ] You marked your model on leads it had never seen
- [ ] You can explain leakage using contract_sent
- [ ] You can explain the difference between predicting who will buy and choosing who to call first
- [ ] Your call list stops when a reply time is missing
- [ ] You wrote one honest sentence about where your model is wrong

[Back to the plan](../../README.md)
