## Machine Sync (SYNC.md)

I work on this project from more than one machine. The cloud folder carries the project files, but not the machine-specific state. The only place for that gap is **`SYNC.md`** at the project root: **Open Items** (work to do, per machine) + **Archive** (short records of items finished on every machine). It is permanent and never deleted. Never create a one-off setup file per machine.

- **Needs sync:** anything the cloud folder does not carry: package installs (brew, apt, npm, pip), runtime versions, browser engines, CLI tools, everything under `~/` (`~/.claude/` user settings, local MCP registrations, symlinks, shell profile, environment variables), OS permissions, keychain entries and CLI logins, scheduled jobs (launchd, cron), desktop apps. If a change in the cloud folder assumes a new dependency on the machine (for example, a tool a new hook needs), that dependency too.
- **Does not need sync:** project files in the cloud folder (code, docs, `.claude/settings*.json`, agents, skills).
- **Workflow:** you notice it → your report says `Sync: SUGGESTION` → I approve → a new `S-NNN` item in SYNC.md (the source machine's row verified in that turn and ✅, the others ⏳) → on the other machines the session-start check reminds me → I give you the SYNC.md path on the machine I choose → you run that machine's items → in the run where the last machine turns ✅, the item becomes an Archive record.
- **Run rule (never skip):** the SYNC.md protocol runs **only when I give you the file path**. When and on which machine is my call. You remind me of pending work at session start and suggest new items, but you never start the protocol on your own, and you never go on to install or repair anything after the reminder. `.claude/multiple-machine/sync_guard.py` (SessionStart) only reads SYNC.md and writes nothing.
- **Sync line (never skip):** every report where you changed something, and every turn where you installed or configured anything, ends with a separate `Sync:` line:
  - `Sync: NOT NEEDED · [one-line reason, e.g. "everything that changed is a project file"]`
  - `Sync: SUGGESTION · [what] · [why it is machine-specific] → if you approve, I'll add it to SYNC.md as S-NNN`

  Never write an item into SYNC.md before I approve it.
