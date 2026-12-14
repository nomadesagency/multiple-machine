# 🔄 SYNC: Machine Sync

> **🤖 CLAUDE, THIS IS AN INSTRUCTION FILE.** If the user gives you this file's path (even with no other text), the request is to **run** it: don't summarize it, don't ask what to do, start at **Protocol → Step 1** below.
>
> **The file path is the only trigger.** The protocol runs only when the user gives you this file's path. The user decides when, and on which machine. The `SYNC GUARD` message at session start is only a reminder: tell the user, don't start the protocol, don't install or repair anything. A keyword such as "sync" does not start the protocol either.
>
> **Permanent file.** Never delete it. It has two parts: **Open Items** (work to do, per machine) and **Archive** (short records of items finished on every machine).
>
> **How to use it:** On whichever machine you're on, open the project and give Claude this file's path. Claude recognizes the machine and works through whatever is pending there.

---

## Machines

| Machine | Hostname | Note |
|---|---|---|
| Home | | |
| Office | | |

---

## What Counts as a Sync Item

- **It is an item:** anything machine-specific that the synced folder does not carry. Package installs (brew, apt, npm, pip), runtime versions, browser engines (Playwright etc.), command-line tools, everything under `~/` (`~/.claude/` user settings, local MCP registrations, symlinks, shell profile, environment variables), OS permissions, keychain entries and CLI logins (`gh auth` etc.), scheduled jobs (launchd, cron), desktop apps and their versions. If a change in the synced folder assumes a new dependency on the machine (for example, a tool that a new hook needs), that dependency too.
- **It is not an item:** project files in the synced folder (code, docs, project settings under `.claude/`, agent and skill files). The cloud sync carries those on its own.
- **Adding an item (Claude):** notice it → say `Sync: SUGGESTION` in your report → user approves → add a new `S-NNN` item under Open Items. Verify the machine where the work was done (the source machine) in the same turn and mark it ✅, the others ⏳. Numbers only go up and are never reused. The format is in **Item Template** at the bottom.

---

## Protocol (when the user gives this file's path, in order)

### Step 1: Recognize the machine
Match the output of `hostname -s` against the **Machines** table.
- No match: ask the user **"Which machine are you on right now?"** (offer the names in the table as options, show the hostname in the question). Write the hostname into the table based on the answer. If it is a new machine, add a row and see the "new machine" note in Step 5.

### Step 2: List pending items
Under **Open Items**, list the items where this machine's row is ⏳, in number order. Tell the user in one line ("S-001 and S-003 are pending on this machine, starting"), don't wait for approval.
- None: say "This machine is up to date" and go to **Step 5**.

### Step 3: Run the items
Follow each item's own protocol (Diagnose → Apply → Verify → Mark) in order.
- If a **stop** condition inside an item is hit (a password, a paid license, a step the user has to do by hand), the item stays ⏳, write the reason in the row's Note, and tell the user. Move on to the next independent item.

### Step 4: Mark
For every finished item, this machine's row becomes: `✅` · date · `hostname -s` · short result note.

### Step 5: Close (items ✅ on every machine)
Every item whose rows are ✅ for all machines in the Machines table is turned into the **Archive** format in this run and removed from Open Items. No separate approval needed. Archive format:
```
### S-NNN · Title · ✅ closed YYYY-MM-DD
- **What was done:** one sentence
- **[Machine 1]:** date, result · **[Machine 2]:** date, result
- **Permanent mechanism:** which hook/script keeps it in place ("none" if none)
- **On a new machine:** one command or step
- **Lesson:** one line, if any
```
The most recently closed item goes on top.

**When a new machine joins:** apply the "On a new machine" line of every Archive item, in order. Add a ⏳ row for that machine to every item under Open Items.

### Step 6: Report
- Per item: what was done, or why it stopped.
- The report ends with two separate lines: `Verification:` (which checks were run) and the `Sync:` line.

---

## Open Items

## Archive

---

## Item Template

Every item added under Open Items uses this format (the example in this section is not read by the session-start check):

```
### S-001 · Install ffmpeg
**Why:** The video script needs ffmpeg. The project file travels with the cloud sync, the ffmpeg install does not.

| Machine | Status | Note |
|---|---|---|
| Home | ✅ 2026-01-15 · home-hostname | Source machine, ffmpeg 7.1 |
| Office | ⏳ | |

**Protocol:**
1. **Diagnose:** does `ffmpeg -version` work?
2. **Apply:** if not, `brew install ffmpeg`.
3. **Verify:** `ffmpeg -version` prints a version line.
4. **Mark:** row ✅ · date · `hostname -s` · version.
```
