# What to connect, and when

You don't need everything on day one. Connect a tool in the week you first use it.

## Start here (week 1)

| Tool | What it's for | Cost |
|---|---|---|
| [Claude](https://claude.ai) | Your coach and builder | Free to start. **Claude Code needs a paid plan**, from about $20 a month |
| A notebook or document | Your notes, in case anything breaks | Free |

Prices and plans change, so check [Claude's pricing page](https://claude.com/pricing).

## Add when you need it

| First needed | Connect | Why | Give it |
|---|---|---|---|
| Week 2 | Google Drive or your files | So Claude can answer from your own documents | Read-only, one folder |
| Week 2 | Gmail or Outlook, calendar | Briefs and drafts | Read and draft. Not send |
| Week 5 | Google Sheets or Excel | Data and checks | One file |
| Week 6 | Your CRM or accounts, such as Zoho, HubSpot or QuickBooks | Dashboards from real numbers | Read-only |
| Week 7 | [GitHub](https://github.com) | Saves your projects and publishes web pages free | Your own account, with two-step sign-in on |
| Week 8 | Lovable, if you prefer building without code | Web apps | A new project |
| Week 9 | FFmpeg and Whisper | Cuts video and writes captions on your computer, free | Ask Claude to check whether you have them |
| Week 10 | ElevenLabs | AI voice | Free to test. Its free plan doesn't allow commercial use |
| Week 11 | [HyperFrames](https://github.com/heygen-com/hyperframes) or Remotion | Animation | Runs on your computer |
| Week 12 | [n8n](https://n8n.io) or Zapier | Automations | A test account |

## How to connect safely

1. Use the **official** connector, inside Claude under Customize, then Connectors.
2. Say yes only to what this week's project needs.
3. Test with a harmless question, such as "What are the names of the files in this folder?"
4. Never paste a password, bank detail or secret key into a chat or a GitHub file.
5. **Don't connect a work account without written permission** from the person who manages it. Practise on a test account first. [This lesson](practice/connect-tools/README.md) shows how, and has a message you can send.
6. Once a month, disconnect what you don't use.

### Example: Google Sheets

**Without a connection,** Claude can't see your sheet. You can still get it checked:

1. In the sheet, click File > Download > Microsoft Excel (.xlsx). This keeps every tab and formula. A CSV keeps one tab and loses the formulas.
2. In a Claude chat, click **+** and attach the file.
3. Ask: "Check the numbers in each tab against the raw data. Tell me which cells are formulas and which are typed."

This is a copy. If the sheet changes, you download and attach it again. A connection removes that step.

**Connect Google Sheets to Claude (once, about 10 minutes)**

1. Open [claude.ai](https://claude.ai) in Chrome, or the Claude desktop app, and sign in.
2. Click **Customize** in the left sidebar, then **Connectors**. If you see **Plugins** instead, click that.
3. Search for `Google Sheets` and open it. It is separate from Google Drive: Drive finds and reads files, Sheets edits them.
4. Click **Connect to Claude** or **Add**, whichever you see.
5. A Google page opens. Choose the Google account that owns the sheet, read what it asks for, then approve. Type your password only on Google's own page, never in a chat.
6. Back in Claude, the connector should be in your list with no Connect button. If it says **Reconnect**, click it and sign in again.
7. Open the connector and look for **Tool permissions**. Set anything that changes a file to **Needs approval**, so Claude asks you first.
8. Start a new chat. Click **+**, then **Connectors**, and check Google Sheets is switched on.
9. Test it with a harmless question. Paste your sheet's link and send: "Read only. List the tab names in this sheet and the first row of each. Do not change anything."
10. Compare the answer with your sheet. If they match, the connection works.

| If this happens | Do this |
|---|---|
| Claude can't find the sheet | You probably connected a different Google account. Disconnect, then connect the one that owns it |
| Claude says it has no access | Click + > Connectors and switch Google Sheets on for this chat |
| There is no Connect button, only Request | It's a company account. Ask the person who manages it |

**To stop it:** Customize > Connectors > Google Sheets > **Disconnect**.

Steps checked on 26 December 2026 against Claude's guides: [connectors](https://claude.com/docs/connectors/getting-started) and [Google files](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors). Button names can change.

**What MCP means:** it's the common plug that lets Claude talk to other tools. Most people only need the ready-made connectors.

## Before you put anything on GitHub

Anyone can copy a key or password from a public file and use it. One security company counted [28.65 million new secrets](https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/) in public GitHub files in 2025. Do this once for each project.

**Check the files first**

1. Ask Claude: "Look through this folder for passwords, keys, tokens, phone numbers, addresses and customer names. List the file and line. Don't show me the secret itself."
2. Move keys into a file called `.env`. Add `.env` to a file called `.gitignore`, so GitHub never receives it.
3. Private projects count too. Don't keep passwords there either.

**Then switch on GitHub's own protection** (free for public projects)

1. Open your project on GitHub and click **Settings**.
2. In the left menu, under Security and quality, click **Advanced Security**.
3. Click **Enable** next to **Dependency graph**, then **Dependabot alerts**, **Secret scanning** and **Push protection**, wherever you see that button. Push protection stops you when a file contains a key it recognises.
4. For an app with code, enable **Code scanning** too.

**If a key has already been on GitHub:** make a new one at the company that gave it to you, and switch off the old one. Deleting it from the file isn't enough, because old versions stay in the history.

**Comfortable with a terminal?** GitHub's security team made a free helper called [gh secure](https://github.com/GitHubSecurityLab/gh-secure). `gh secure status` shows what's missing and changes nothing. Look at `gh secure --yes --dry-run` before you let it change anything, then check secret scanning in Settings yourself, because it doesn't switch that on.

These settings are a start. They don't replace checking who can see your data. Steps checked against [GitHub's guide](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository) on 28 December 2026.

## If your internet is slow or costly

- Read the week's steps first, then download videos on Wi-Fi using YouTube's own offline option where you have it.
- Choose the shorter video. One is enough.
- Do video editing and automation work online only when needed.
- An 8 GB laptop is fine for everything here. Heavy AI video should run online, not on your computer.

## Before you install anything from a post or video

People share long lists of GitHub links. Some are misspelled, deleted or unsafe. Ask Claude:

> Before installing this, check that the link exists, who made it, when it was last updated and what it can access. Read its instructions and tell me about anything risky. Don't run it until I say yes.
