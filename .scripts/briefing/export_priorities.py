#!/usr/bin/env python3
"""Export open P0/P1 tasks from Tasks.md to JSON for the cloud morning briefing.

Tasks.md is the single source of truth. Priority comes from the `## P0`/`## P1`
section headings. Blocked tasks (`- [b]`) are excluded: they are not actionable.
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

VAULT = Path(__file__).resolve().parents[2]
TASKS = VAULT / "03-Tasks" / "Tasks.md"


def parse(md: str):
    out = []
    priority = None
    current = None
    # "## P1 - Important (max 5)" -> P1 ; any other ## heading clears priority
    head = re.compile(r"^##\s+(P[0-3])\b")
    other_h2 = re.compile(r"^##\s+")
    task = re.compile(r"^-\s*\[(?P<state>[^\]])\]\s*(?P<body>.*)$")

    for line in md.splitlines():
        m = head.match(line)
        if m:
            priority = m.group(1)
            current = None
            continue
        if other_h2.match(line):
            priority = None
            current = None
            continue

        m = task.match(line)
        if m:
            current = None
            if priority is None:
                continue
            state = m.group("state")
            if state != " ":          # [x] done, [b] blocked -> not actionable
                continue
            body = m.group("body")
            tid = None
            tm = re.search(r"\^(task-[0-9]{8}-[0-9]+)", body)
            if tm:
                tid = tm.group(1)
            cu = None
            cm = re.search(r"\((https://app\.clickup\.com/t/[^)]+)\)", body)
            if cm:
                cu = cm.group(1)
            title = body.split("|")[0]
            title = re.sub(r"\*\*(.*?)\*\*", r"\1", title).strip()
            current = {
                "id": tid,
                "priority": priority,
                "title": title,
                "clickup_url": cu,
                "notes": [],
            }
            out.append(current)
            continue

        # indented continuation lines belong to the task above
        if current is not None and line.strip() and line[:1] in ("\t", " "):
            s = line.strip().lstrip("-").strip()
            if s and not s.startswith("Pillar:"):
                current["notes"].append(s)
            elif s.startswith("Pillar:"):
                pm = re.match(r"Pillar:\s*([^|]+)", s)
                if pm:
                    current["pillar"] = pm.group(1).strip()
        elif not line.strip():
            current = None
    return out


def main():
    if not TASKS.exists():
        print(f"ERROR: {TASKS} not found", file=sys.stderr)
        return 1
    tasks = parse(TASKS.read_text(encoding="utf-8"))
    rank = {"P0": 0, "P1": 1}
    top = [t for t in tasks if t["priority"] in rank]
    top.sort(key=lambda t: rank[t["priority"]])
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": "03-Tasks/Tasks.md",
        "counts": {
            "p0": sum(1 for t in tasks if t["priority"] == "P0"),
            "p1": sum(1 for t in tasks if t["priority"] == "P1"),
            "exported": len(top),
        },
        "tasks": top,
    }
    out = VAULT / "System" / ".dex" / "priorities.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"wrote {out}")
    print(f"P0={payload['counts']['p0']} P1={payload['counts']['p1']} exported={len(top)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
