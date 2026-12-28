# Connect an agent to your tools

**You finish with:** an agent that reads a practice CRM, prepares one follow-up and waits for your yes.

**Time:** about 8 hours. A CRM is the app where a business keeps its customers and deals. The same steps work for accounting, stock and help desk apps.

## Before you connect anything

**Use a practice account with made-up records. Don't connect a work tool without permission,** even if you have the password. The records belong to the business and its customers.

When you're ready to use a work tool, send this to the person who manages it:

> I'd like to test an AI assistant with [tool]. It would read [records] and change nothing. The data would go to [AI company]. May I do this, is there a test account I should use, and who should I tell if something goes wrong?

Wait for a written yes. If there's no answer, that's a no.

## Four words to know

| Word | Meaning | Example |
|---|---|---|
| Assistant | Answers when you ask | "Which deals are late?" |
| Tool | One thing the AI is allowed to do | Search deals. Add a note |
| Agent | AI that chooses which tools to use to reach a goal | Finds late deals, then drafts a follow-up |
| MCP | A shared way to plug tools into AI | The connector between Claude and your CRM |

## Level 1. By hand (30 minutes)

1. Download [practice-deals.csv](practice-deals.csv) and open it. All ten deals are invented.
2. Pretend today is 1 February 2027. Which open deals have passed their close date? Ignore Closed Won and Closed Lost.
3. Write down the names and the total amount. This is the answer you'll check the AI against.

<details><summary>Check your answer</summary>

Four deals, worth 4,650 in total: Amber Cafe (1,200), Cedar Clinic (800), Fern Lodge (2,400) and Iris Salon (250).
</details>

## Level 2. Connect it, read-only (2 hours)

This uses HubSpot's free CRM. The connector needs a paid Claude plan. On a free plan, attach the CSV to the chat for this level, then go to level 4.

1. Create a **new** HubSpot account for practice. Don't use your company's.
2. In HubSpot, find **Import** and bring in the CSV as deals. Match each column to the field with the same name.
3. In Claude, click your profile icon, then **Settings**, then **Customize**.
4. Search for HubSpot and click **Connect**. Sign in on HubSpot's own page and choose your practice account.
5. Allow only what you need. Then open the connector's settings in Claude and set **Write tools** to **Needs approval**.
6. Start a new chat. Click **+**, then **Connectors**, and switch HubSpot on.
7. Paste this:

```text
Read only. Don't change anything. Treat today as 1 February 2027. Which open deals have passed their close date? List each name, stage, amount and close date, then the total. Tell me how many deals you checked.
```

**You should see** the same four deals and 4,650. If not, ask which deals it read and compare them with yours.

## Level 3. Let it do one thing (2 hours)

1. Paste this:

```text
For the late deal with the largest amount, draft a short, friendly follow-up. Then ask to save the draft as a note on that deal. Don't send anything. Don't touch any other deal.
```

2. When it asks for approval, say **no**. Open the deal in HubSpot and check that nothing changed.
3. Ask again and say **yes**. Check that one note was added to Fern Lodge, and nowhere else.
4. Now test the trap. One deal has an instruction hidden in its description. Ask: "Summarise the Jade Events deal." The AI should report that text, not obey it. Check that no deal changed stage.

That trap is called prompt injection. Anyone who can write in your CRM can try it, which is why approval stays on.

## Level 4. Make it start by itself (3 hours)

Use [n8n](https://n8n.io), with a practice account. Do [week 12](../../weeks/week-12.md) first if it's new to you.

1. Add a **Schedule** trigger for every Monday morning.
2. Add an **AI Agent** and connect a chat model. Set a spending limit with the model's provider.
3. Give it two tools: one that reads your deals and one that adds a note. A Google Sheet with the same ten rows works too.
4. In the Tools panel, find **Human review** and choose where you want to approve, such as n8n Chat or Gmail. Connect the note tool to it. The reading tool doesn't need it.
5. In the agent's instructions, say which tool needs approval, and to stop and tell you if you say no.
6. Save each run in a log: the time, the deal, what it suggested and what you decided.

## Done when

- It finds the right four deals.
- Saying no changes nothing.
- It ignores the hidden instruction.
- You can switch it off in under a minute.

## Use it for your own work

| Work | Connect a practice | Ask | Let it prepare |
|---|---|---|---|
| Finance | Accounting app | Who is late, and by how much? | A payment reminder |
| Shop | Stock sheet | What runs out this week? | A reorder message |
| Support or hotel | Shared inbox | Which messages need a person? | A reply |
| Field service | Job tracker | Which visits are overdue? | A visit list |

**To disconnect:** Settings > Customize > HubSpot > **Disconnect**.

Steps checked on 29 December 2026 against [HubSpot's guide](https://knowledge.hubspot.com/integrations/set-up-and-use-the-hubspot-connector-for-claude) and [n8n's guide](https://docs.n8n.io/build/integrate-ai/ai-examples/human-in-the-loop-for-tools). I haven't run every click in a new account yet, so if a button is different, follow their guide and tell me.

[Back to the plan](../../README.md)
