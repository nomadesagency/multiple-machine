---
name: setup
description: Sets up multiple-machine in the current project. Creates SYNC.md, a permanent checklist of machine-specific setup steps (packages, CLI tools and logins, ~/.claude settings, OS permissions) with a status per machine, adds a read-only session-start reminder, and adds the rules to CLAUDE.md. Use when the user says "set up multiple-machine", "install multiple-machine", "set up machine sync", or asks to keep several computers in step on a project that lives in a synced folder.
---

# multiple-machine setup

The setup steps are in `PROMPT.md` at the plugin root. Plugin root: `${CLAUDE_PLUGIN_ROOT}`. If that expression has not been replaced with a real path, the plugin root is two folders above this skill's folder (`skills/setup/` → root).

1. Read `PROMPT.md` at the plugin root.
2. Follow its steps in order, completely. Where it says "stop", stop and ask the user.
3. In Step 3, don't download anything: copy the three files from the plugin root (`sync/sync_guard.py`, `template/SYNC.md`, `template/CLAUDE-section.md`) to the places Step 3 names. Then continue with the rest of Step 3 (reading the files). In Step 5b (Codex), copy `template/AGENTS-section.md` from the plugin root the same way.

The files are copied into the project because the session-start check runs from the project's `.claude/settings.json` and travels to the other machines with the synced folder. The other machines don't need this plugin.
