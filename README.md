# multiple-machine

One checklist for everything your cloud folder doesn't carry, for people who run Claude Code on the same project from several computers.

Your project lives in Google Drive, Dropbox, iCloud Drive or OneDrive, so the files follow you. The machine itself doesn't: packages you installed, CLI tools and their logins, `~/.claude/` settings, your shell profile, OS permissions, scheduled jobs. You set something up on the office Mac, switch to the laptop, and a script fails for a reason you forgot weeks ago.

multiple-machine gives Claude one permanent file, `SYNC.md`, where every machine-specific step is written down once, with a status per machine, and run on each machine when you say so.

## How it works

```
 Machine A (you set something up)          SYNC.md (in the synced folder)            Machine B (later)
 ─────────────────────────────────        ───────────────────────────────          ─────────────────────────
 Claude notices it is machine-specific →   S-004 · Install ffmpeg                    session starts →
 "Sync: SUGGESTION" → you approve      →     Machine A  ✅ 2026-03-02                 "S-004 pending here"
                                             Machine B  ⏳                           you give the SYNC.md path →
                                             Diagnose → Apply → Verify → Mark          Claude runs S-004, marks ✅
                                                                                      all ✅ → item moves to Archive
```

- **`SYNC.md`** (project root): a permanent file with two parts. **Open Items**: each item (`S-001`, `S-002`, ...) has a status row per machine and its own Diagnose → Apply → Verify → Mark steps. **Archive**: once every machine is ✅, the item becomes a short record with a one-line "On a new machine" step, so a new computer can be brought up to date from the archive alone.
- **`sync_guard.py`** (SessionStart hook): reads SYNC.md and tells Claude what is pending on this machine and on the others, or that this machine isn't in the table yet. It only reads. It never writes, installs or repairs. When there is nothing to say, it says nothing.
- **A `CLAUDE.md` section**: tells Claude what counts as machine-specific, to suggest new items instead of adding them, and to end every report with a `Sync:` line (`NOT NEEDED · reason` or `SUGGESTION · what · why`). This line is what keeps machine-specific work from slipping past you.

**The one rule:** the protocol runs only when you give Claude the path to `SYNC.md`. You decide when and on which machine. A reminder at session start is just a reminder, and a word like "sync" in a message doesn't start anything.

## Install

Claude does the setup. Open the project in Claude Code, then pick one of three ways.

**1. Plugin (recommended):** type this in Claude Code:

```
/plugin install multiple-machine --marketplace nomadesagency/multiple-machine
```

Start a new session and say **"set up multiple-machine"**. On Claude Code older than 2.1.275 it takes two lines:

```
/plugin marketplace add nomadesagency/multiple-machine
/plugin install multiple-machine@multiple-machine
```

The plugin is only needed for setup. You don't need it on your other machines.

**2. Copy and paste:** open [PROMPT.md](PROMPT.md), click the copy icon at the top right, paste it into Claude Code.

**3. One line:** type this in Claude Code:

```
Read and follow the instructions at https://raw.githubusercontent.com/nomadesagency/multiple-machine/main/PROMPT.md
```

Read the instructions yourself first. It's a good habit to know what a text from a URL says before you have Claude follow it.

**Your other machines:** once the cloud sync finishes, open the project in Claude Code and give Claude the path to `SYNC.md`. It writes that machine's hostname into the table and runs whatever is pending there.

## Codex too

If you also run OpenAI Codex on the project, setup appends a short section to `AGENTS.md`. Codex has no session-start hook, so the section tells it to run `sync_guard.py` by hand when a session starts, to end its reports with the same `Sync:` line, and never to run the protocol on its own.

## Day to day

- You install or configure something. Claude's report ends with `Sync: SUGGESTION · Playwright Chromium · browser engines live in ~/Library/Caches, not in the project → if you approve, I'll add it to SYNC.md as S-005`. You say yes.
- Next morning on another machine, the session opens with `Pending sync items on this machine (Office): S-005 Playwright Chromium.`
- When it suits you, you paste the path to `SYNC.md`. Claude runs S-005's steps, verifies them, and marks the row ✅. If a step needs your password or a click in a settings window, the item stays ⏳ with a note and Claude tells you what to do.
- When the last machine turns ✅, the item is condensed into the Archive.

## Files

| File | Goes to | What it is |
|---|---|---|
| `template/SYNC.md` | `SYNC.md` (project root) | The checklist: machines table, protocol, open items, archive, item template |
| `sync/sync_guard.py` | `.claude/multiple-machine/sync_guard.py` | The read-only session-start check |
| `template/CLAUDE-section.md` | appended to `CLAUDE.md` | The rules Claude follows |
| `template/AGENTS-section.md` | appended to `AGENTS.md` (Codex only) | The same rules for Codex, which has no session-start hook |
| `PROMPT.md` | (not copied) | The setup instructions Claude follows |

## Requirements

- macOS or Linux (WSL included; native Windows isn't supported yet)
- `python3` (on macOS, the Command Line Tools: `xcode-select --install`)
- The project in a synced folder (or a git repo you pull on every machine)
- Claude Code (terminal, VS Code extension, or the desktop app's Code tab)

## Where it has been tested

| Setup | Status |
|---|---|
| macOS + Google Drive + VS Code, three machines | In daily use since September 2026: 13 items so far, 12 closed on every machine and archived |
| `sync_guard.py` scenarios | Machine pending, other machines pending, unknown hostname, every machine done, empty checklist, missing SYNC.md, broken file, template example ignored: all pass |
| Dropbox, iCloud Drive, OneDrive, Linux | Same mechanism, not tested live |

## Good to know

- If SYNC.md is edited on two machines at the same moment, the cloud service may leave a conflict copy (`SYNC (1).md`). Merge it by hand and delete the copy.
- Machine names are yours to pick, and any number of machines works: `sync_guard.py` reads the list from the Machines table, nothing is hard-coded. A new machine joins by adding a row; Claude then walks through the Archive's "On a new machine" steps.
- Secrets (API keys, passwords) never go into SYNC.md. An item can say where a key lives and how to check it, not the key itself.
- Built for one person's machines. It wasn't designed for a team sharing one checklist.

## Uninstall

Remove the `sync_guard.py` hook from `.claude/settings.json`, delete `.claude/multiple-machine/`, and remove the "Machine Sync" section from `CLAUDE.md`. Keep or delete `SYNC.md` as you like. Since these are project files, the change reaches your other machines through the cloud sync. To remove the plugin as well: `/plugin uninstall multiple-machine`.

## Read first

- Provided "as is", without warranty.
- An independent project. Not affiliated with, endorsed or supported by Anthropic. "Claude" and "Claude Code" are trademarks of Anthropic, PBC.

## License

[MIT](LICENSE)

## Contact

Issues are closed. [nomadesagency.com](https://nomadesagency.com)
