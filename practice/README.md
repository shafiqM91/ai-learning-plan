# Practice: one report, four levels

**You finish with:** a report that builds itself, and stops when the data is wrong.

**Time:** about 3 hours. You don't need to like football. The match is invented, and the same four levels work for orders, stock, invoices or attendance.

| Level | What you do | What you learn |
|---|---|---|
| 1. By hand | Make the table yourself | What a right answer looks like |
| 2. With AI | AI makes the same table. You mark it | Prompting and checking |
| 3. Connected | Claude works inside your real sheet | Connections and permissions |
| 4. Automatic | Paste new data and the report builds itself | Trigger, steps, check, output |

**You can skip any task.** Read the level so you know the idea, then go on. Already know it? Type "I know this" and Claude will ask three questions before marking it done.

**The files:** [practice-match.csv](practice-match.csv), [broken-match.csv](broken-match.csv) and [match-report.gs](match-report.gs). They're in the practice folder of the kit you downloaded.

**What xG means:** the expected chance of a shot becoming a goal. 0.44 means 44 in 100 shots like it would go in.

## Level 1: by hand (30 minutes)

*Skip it if you already use COUNTIF and SUMIF. Do steps 1 to 3 anyway, because levels 2 and 3 need the `shots` tab, and use the answer sheet in step 8. Level 3 also checks against the `summary` tab, so leave that line out of its prompt.*

1. Go to [sheets.new](https://sheets.new). Click the title at the top left and type `Match practice`.
2. Click **File > Import > Upload**. Choose `practice-match.csv`, then **Replace current sheet**, then **Import data**.
3. At the bottom left, double-click the tab name, type `shots` and press Enter. **The formulas look for exactly this name. Any other name gives `#REF!`.**
4. Read the rows first. Which shot had the best chance? Which goal was least likely? Write both down.
5. Click **+** at the bottom left. Rename the new tab `summary`.
6. Fill one cell at a time:

   | Cell | Type this |
   |---|---|
   | A1 | `Team` |
   | B1 | `Shots` |
   | C1 | `Goals` |
   | D1 | `xG` |
   | A2 | `Lake City` |
   | A3 | `Hill Town` |
   | B2 | `=COUNTIF(shots!B:B, A2)` |
   | C2 | `=SUMIF(shots!B:B, A2, shots!D:D)` |
   | D2 | `=SUMIF(shots!B:B, A2, shots!E:E)` |

7. Select B2 to D2. Drag the small dot at the bottom right corner of D2 down to row 3.
8. Compare. This is your answer sheet for every level:

   | Team | Shots | Goals | xG |
   |---|---|---|---|
   | Lake City | 6 | 2 | 1.01 |
   | Hill Town | 5 | 1 | 0.53 |

**If you see `#REF!`,** the first tab isn't named `shots`. **If you see 0,** the team name is spelled differently.

*Answers to step 4: best chance, Player 7, minute 66 (0.44). Least likely goal, Player 11, minute 33 (0.03).*

## Level 2: with AI (30 minutes)

*Skip it if you have used AI in a spreadsheet. Nothing later needs it, but do try step 5 once.*

Use Gemini inside Google Sheets, or Claude with the file attached. Free Gemini accounts get only a few requests a month.

1. **Gemini:** click **Gemini** in the top menu, then the option that starts with "Ask Gemini". **Claude:** in your sheet click File > Download > Microsoft Excel (.xlsx), then attach that file to a chat with **+**.
2. Paste this:

   ```text
   Use only the tab named shots. Each row is one shot. Column B is the team, column D is 1 if it was a goal, and column E is the xG. Make a table with one row per team and four columns: Team, Shots, Goals, total xG. Use formulas, not typed numbers. Put it in a new tab named ai. Do not change the tabs named shots or summary.
   ```
3. Compare the six numbers with your answer sheet.
4. Click one of its numbers and look at the bar above the columns. It should start with `=`.
5. **Test whether it updates.** In `shots`, change D2 from 0 to 1. Lake City's goals should go up by one. Press Ctrl+Z, or Cmd+Z on a Mac, to put it back.

**Remember this question for every AI result: if the data changes, does this change too?**

## Level 3: connected (45 minutes)

*Skip it if you don't want to connect your account. Level 4 works without it.*

1. Connect Google Sheets to Claude. Every click is in [SETUP.md](../SETUP.md#example-google-sheets).
2. Paste this into Claude, with your sheet's link and your own title:

   ```text
   Where to look: the Google Sheet at [link], tab "shots".
   What to make: one new tab named "shot map" with a scatter chart of all the shots. Use x across from 60 to 120 and chart_y up from 0 to 80. Give each team its own colour and show goals in red. Title: [your title].
   It must be live: use formulas that read the "shots" tab, so the chart changes when the data changes.
   What not to touch: do not change or delete any other tab.
   How to check: confirm there are 11 shots and 3 goals, and that they match the "summary" tab.
   What to report: tell me what you changed, what you checked and anything that didn't work.
   ```
3. Test it. In `shots`, click F2, type `65` and press Enter. One dot should jump to the left.
4. **Put it back.** Press Ctrl+Z and check F2 says `104.2`.

Those six lines work for any connected tool.

## Level 4: automatic (60 minutes)

*Skip it if you only want to use AI, not automate. You can start here with a blank sheet. The plan returns to automation in week 12.*

| Part | In this report |
|---|---|
| **Trigger:** what starts it | You paste a match |
| **Steps:** what it does | Counts shots, goals and xG, draws the chart, drafts three findings |
| **Check:** what can stop it | A missing team, an impossible number, a copied row |
| **Output:** what you get | A draft that waits for you to approve it |

AI wrote this script, but the script uses no AI when it runs. It costs nothing and gives the same answer every time. **Use AI to build the machine. Use plain rules for the numbers.**

### Install it

1. In your sheet, click **Extensions > Apps Script**. A new browser tab opens.
2. Click inside the code box, press **Ctrl+A**, then **Delete**.
3. Open `match-report.gs` with Notepad or TextEdit. Select everything, copy it, and paste it into the code box.
4. Press **Ctrl+S** to save. **Don't click Run.** It starts by itself.
5. Go back to your sheet and reload the page. After a few seconds you should see two new tabs: `new match` and `report`.

**No new tabs?** Go back to Apps Script, check that all the code is there, save, and reload the sheet again.

### Test it with good data

1. Open `practice-match.csv` with Notepad or TextEdit. Select everything and copy it.
2. In your sheet, click the `new match` tab, then cell **A1**. Paste.
3. Wait about ten seconds, then click `report`.
4. Compare it with your answer sheet from level 1.

**Paste the data. Don't use File > Import,** because the script starts on a paste.

### Test it with bad data

1. Do the same with `broken-match.csv`.
2. `report` should say **STOPPED** and list two problems, with no table and no chart.
3. In `new match`, click B5 and type `Lake City`. Click E8 and type `0.12`.
4. The report should now build itself.
5. Read it. If you agree with it, tick the box next to **Approved?**.

## Done when

- [ ] Your table by hand matches the answer sheet
- [ ] You can say one thing the AI got wrong, or that you had to explain twice
- [ ] The connected chart moved when you changed the data
- [ ] The broken file was stopped
- [ ] You can name the trigger, steps, check and output of one task in your own work

## Now use your own work

```text
I have a report I make by hand: [report]. The data comes from [where]. Help me take it through four levels: by hand once, with AI, connected, then automatic. First ask me what a right answer looks like and which mistakes happen most. The automation must stop when data is missing or impossible, and wait for my approval. Use invented data until I say it works.
```

[Back to the plan](../README.md)
