## Machine Sync (SYNC.md) · Codex

The rules are the same as in `CLAUDE.md` → Machine Sync. What differs for Codex:

- **No session-start hook in Codex.** At the start of a session, run `python3 .claude/multiple-machine/sync_guard.py`. If it prints a `SYNC GUARD` reminder, tell me in one line at the top of your reply. It only reads; never go on to install or repair anything after it.
- **Run rule (never skip):** the SYNC.md protocol runs only when I give you the file path. You never start it on your own.
- **Suggest, don't write:** when you leave something machine-specific behind (a package, a CLI tool, a login, anything under `~/`), end your report with `Sync: SUGGESTION · [what] · [why it is machine-specific]`. Otherwise `Sync: NOT NEEDED · [reason]`. Never write an item into SYNC.md before I approve it.
- If this project gives SYNC.md to one agent only (for example "only Claude writes SYNC.md"), follow that: suggest in your report and leave the writing to that agent.
