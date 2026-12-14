# 🔄 multiple-machine: one checklist for everything your cloud folder doesn't carry

This is a setup instruction. Claude, follow the steps below in order. Where a step says "stop", stop and ask me. Don't guess.

## What is being set up?
I work on this project from more than one computer. The project sits in a synced cloud folder (Google Drive, Dropbox, iCloud Drive, OneDrive), so the files travel. What does not travel is the machine-specific state: installed packages, CLI tools and their logins, `~/.claude/` user settings, shell profile, OS permissions, scheduled jobs. When I set something up on one machine, the others don't know about it, and things break quietly when I switch.

After setup:
- **`SYNC.md`** at the project root is a permanent checklist. Each item (`S-001`, `S-002`, ...) has a status row per machine (✅ / ⏳) and its own Diagnose → Apply → Verify → Mark steps.
- **A session-start check** (SessionStart hook) reads SYNC.md and tells you what is pending on this machine and on the others. It only reads. It never runs anything.
- **A section in the project's `CLAUDE.md`** tells you when something is machine-specific, to suggest a new item, and to end reports with a `Sync:` line.
- **The protocol runs only when I give you the SYNC.md path.** I decide when and where.

## Step 1 · Check the environment
- **Claude Code (terminal, VS Code extension, the desktop app's Code tab):** continue.
- **The desktop app's Chat tab:** it can't run commands. Stop and tell me: "This setup doesn't work in the Chat tab. Give the prompt again in the Code tab or in VS Code."
- **Windows (outside WSL):** stop and tell me "Windows isn't supported yet." macOS and Linux are supported.
- Run `python3 --version`. If it's missing or the macOS Command Line Tools installer pops up, stop and suggest `xcode-select --install`. Don't install without approval.

## Step 2 · Confirm the project is in a synced folder
The project root is this session's working folder. Show me the path and check that it's in a cloud folder:
- macOS: `~/Library/CloudStorage/` (Google Drive, Dropbox, OneDrive), `~/Library/Mobile Documents/com~apple~CloudDocs/` (iCloud Drive)
- Linux or older installs: the path contains `Dropbox`, `Google Drive` or `OneDrive`

If it isn't, stop and ask me. This setup depends on the project living in a synced folder. (A git repo that I pull on every machine also works; tell me if that's the case.)

If `SYNC.md` already exists at the project root, stop and show me its first lines. Don't overwrite it.

## Step 3 · Download the files and read them
```bash
mkdir -p .claude/multiple-machine
base="https://raw.githubusercontent.com/nomadesagency/multiple-machine/main"
curl -fsSL "$base/sync/sync_guard.py" -o .claude/multiple-machine/sync_guard.py
curl -fsSL "$base/template/SYNC.md" -o SYNC.md
curl -fsSL "$base/template/CLAUDE-section.md" -o .claude/multiple-machine/CLAUDE-section.md
```
If you opened these instructions through the `multiple-machine` plugin, don't download: copy the same three files from the plugin root (`sync/sync_guard.py`, `template/SYNC.md`, `template/CLAUDE-section.md`) to the same places.

Read all three and tell me in one sentence what each does. If you see anything unexpected (deleting files, network requests, writing outside the project), stop.

## Step 4 · Name my machines
Ask me: **"Which machines do you work on, and which one is this?"** (for example: Home, Office, Laptop). Short names, one word each if possible.

Fill in the **Machines** table in `SYNC.md`: one row per machine. Write this machine's hostname (`hostname -s`) in its row. Leave the other hostnames empty; each machine fills in its own the first time I give you the SYNC.md path there.

## Step 5 · Add the rules to CLAUDE.md
Append the contents of `.claude/multiple-machine/CLAUDE-section.md` to the project's `CLAUDE.md` (create the file if there is none; if it already has a "Machine Sync" section, stop and show it to me). Then delete `.claude/multiple-machine/CLAUDE-section.md`.

## Step 5b · Codex too? (skip if no one uses Codex here)
If the project root has an `AGENTS.md`, or I tell you I also use OpenAI Codex on this project: copy `template/AGENTS-section.md` (download it like Step 3, or copy it from the plugin root) and append it to `AGENTS.md` (create the file if there is none; if it already has a "Machine Sync" section, stop and show it to me). Codex has no session-start hook, so this section tells it to run the check by hand.

## Step 6 · Add the session-start check
Add this hook to `.claude/settings.json` (the project's file, not `settings.local.json`: this file travels to the other machines):

```json
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/multiple-machine/sync_guard.py\" 2>&1 || true",
            "timeout": 15
          }
        ]
      }
    ]
  }
}
```
If the file exists, don't touch the existing settings or hooks; add this one to the `SessionStart` list. Then check it's valid JSON (`python3 -m json.tool .claude/settings.json`).

Run the check by hand: `python3 .claude/multiple-machine/sync_guard.py`. It should either print nothing (no open items yet, this machine is in the table) or a short `SYNC GUARD` reminder.

## Step 7 · Look for existing gaps (suggest, don't add)
Look at what this project needs on a machine that the cloud folder doesn't carry: tools that scripts and hooks call, packages imported by the code, MCP servers, CLI logins. Give me a short list of candidates in the `Sync: SUGGESTION` format. Don't add anything to SYNC.md until I approve each one.

## Step 8 · Tell me
> ✅ multiple-machine is set up. Project: [path] · Checklist: SYNC.md ([N] machines) · Rules: CLAUDE.md → Machine Sync · Session-start check: .claude/settings.json.
> On your other machines: once the cloud sync finishes, open the project in Claude Code and give me the SYNC.md path. I'll write that machine's hostname into the table and run whatever is pending there.

## Notes (show me)
- The protocol never runs on its own. At session start you get a reminder; you decide when to run it by giving Claude the SYNC.md path.
- If the same SYNC.md is edited on two machines at the same moment, the cloud service may leave a conflict copy (`SYNC (1).md`). Merge it by hand and delete the copy.
- Items that need a password, a paid license or a click in a settings window stay ⏳ with a note. Claude tells you what to do by hand.
