#!/usr/bin/env python3
"""multiple-machine session-start check (Claude Code SessionStart hook).

READS the SYNC.md file at the project root and reminds Claude of pending
machine-sync items. It never writes a file, never installs or repairs anything.
The SYNC.md protocol runs only when the user gives Claude the file's path.

Reports:
  - items pending on this machine
  - items pending on the other machines
  - a hostname that is not in the Machines table
  - items done on every machine that are waiting to be archived
Prints nothing when there is nothing to remind. Always exits 0.

Usage:  python3 sync_guard.py [--file /path/to/SYNC.md]
Test:   SYNC_HOST=<hostname> python3 sync_guard.py --file /path/to/SYNC.md
"""
import os
import re
import socket
import sys
from pathlib import Path

HEADER = ("SYNC GUARD (Claude: mention this to the user when the session starts. Do NOT run "
          "the protocol and do not install or repair anything; SYNC.md runs only when the "
          "user gives you its path):")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def section(text, title):
    m = re.search(r"^## " + re.escape(title) + r"[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def machine_of(cell, machines):
    for m in machines:
        if cell == m or cell.startswith(m + " "):
            return m
    return None


def main():
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    path = root / "SYNC.md"
    if "--file" in sys.argv:
        path = Path(sys.argv[sys.argv.index("--file") + 1])
    if not path.exists():
        print(HEADER)
        print("- ⚠️ SYNC.md not found ({}). The cloud sync may not have finished yet.".format(path))
        return
    text = path.read_text(encoding="utf-8")

    # Machines table: first column is the machine name, second is its hostname
    machines, hosts = [], {}
    for line in section(text, "Machines").splitlines():
        if not line.startswith("|"):
            continue
        c = cells(line)
        if len(c) < 2 or not c[0] or set(c[0]) <= set("-: ") or c[0] == "Machine":
            continue
        machines.append(c[0])
        if c[1]:
            hosts[c[1]] = c[0]
    if not machines:
        return
    host = os.environ.get("SYNC_HOST") or socket.gethostname().split(".")[0]
    me = hosts.get(host)

    # Open Items: status of every S-NNN item per machine
    items = []
    for block in re.split(r"^(?=### S-\d+)", section(text, "Open Items"), flags=re.M):
        head = re.match(r"### (S-\d+)\s*·\s*(.+)", block)
        if not head:
            continue
        status = {}
        for line in block.splitlines():
            if not line.startswith("|"):
                continue
            c = cells(line)
            name = machine_of(c[0], machines) if c else None
            if name and len(c) > 1 and ("✅" in c[1] or "⏳" in c[1]):
                status.setdefault(name, "✅" in c[1])
        items.append((head.group(1), head.group(2).strip(), status))

    def pending(machine):
        return [(n, t) for n, t, s in items if not s.get(machine, False)]

    msgs = []
    if me is None:
        msgs.append("❓ This machine's hostname ({}) is not in the SYNC.md Machines table. "
                    "It gets added when the user gives you the SYNC.md path.".format(host))
    else:
        mine = pending(me)
        if mine:
            msgs.append("🔄 Pending sync items on this machine ({}): {}.".format(
                me, " · ".join("{} {}".format(n, t) for n, t in mine)))
    others = []
    for m in machines:
        if m == me:
            continue
        p = pending(m)
        if p:
            others.append("{} {} ({})".format(m, len(p), ", ".join(n for n, _ in p)))
    if others:
        msgs.append("Pending on other machines: {}.".format(" · ".join(others)))
    done = [n for n, _, s in items if all(s.get(m, False) for m in machines)]
    if done:
        msgs.append("📦 Done on every machine, waiting to be archived: {} "
                    "(the summary is also written when the SYNC.md path is given).".format(", ".join(done)))

    if msgs:
        if me is None or pending(me) or others:
            msgs.append("To run it, the user gives you the SYNC.md path.")
        print(HEADER)
        for m in msgs:
            print("- " + m)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # never breaks session start
        print(HEADER)
        print("- ⚠️ sync_guard could not read SYNC.md: {}".format(e))
    sys.exit(0)
