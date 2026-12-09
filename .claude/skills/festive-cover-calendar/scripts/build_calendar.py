#!/usr/bin/env python3
"""Build an Omnisient festive-season cover calendar as Design-type canvas files.

Usage:
    python3 build_calendar.py config.json OUT_DIR

Writes OUT_DIR/Main.dc.html and OUT_DIR/canvas.json, and prints a cover summary
(team size, lowest-cover day, low-cover days, per-week counts) to check before publishing.

Config (JSON):
{
  "team": "Customer Success",              # shown in the header eyebrow
  "title": "Festive season cover",          # optional
  "start": "2026-11-23", "end": "2027-01-15",  # snapped to Monday / Friday
  "show_contacts": true,                    # false removes the contact numbers block
  "low_cover_threshold": 4,                 # optional; default = 40% of team, min 1
  "holidays": {                             # region -> {date: name}
    "SA": {"2026-12-16": "Day of Reconciliation"}
  },
  "groups": [
    {"name": "Data Science", "people": [
      {"name": "Don", "region": "SA",
       "leave": ["2026-11-01..2026-12-11"],     # single dates or "from..to" (inclusive)
       "support": ["2026-12-22"],               # on support/standby duty (counts as available)
       "leave_support": [],                     # on leave but on call (counts as away)
       "note": "Off until 11 Dec",              # optional; generated when missing
       "phone": "+27 64 655 9750"}              # optional
    ]}
  ]
}
"""
import json, math, sys
from datetime import date, timedelta as td
from pathlib import Path

INK = "#1D242D"; NAVY = "#2F2E8C"; MUTED = "#626973"; LINE = "#DBDCDD"
INBG = "#EFEFF0"; HOLBG = "#BFBEDB"; HOLTX = "#232369"
LOWBG = "#FFF8E6"; LOWTX = "#7A5200"; LOWBD = "#FFB603"
SUPBG = "#F1F8EB"; SUPBD = "#75BB34"; SUPTX = "#3D6B12"
BLUE = "#1678D1"; BLUE_LIGHT = "#E8F2FA"; BLUE_DARK = "#115A9D"
WDN = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
CELL, GAP, WGAP, NAME = 30, 3, 10, 170


def d(s):
    return date.fromisoformat(s)


def expand(items):
    out = set()
    for it in items or []:
        if ".." in it:
            a, b = it.split("..")
            a, b = d(a), d(b)
            out |= {a + td(i) for i in range((b - a).days + 1)}
        else:
            out.add(d(it))
    return out


def mon(x):
    return x.strftime("%b")


def fmt(x):
    return f"{WDN[x.weekday()]} {x.day} {mon(x)}"


def short(x):
    return f"{x.day} {mon(x)}"


def ranges(days):
    days = sorted(days)
    out = []
    for x in days:
        if out and x - out[-1][1] == td(days=1):
            out[-1][1] = x
        else:
            out.append([x, x])
    return out


def auto_note(off, start, end):
    rs = [r for r in ranges(off) if r[1] >= start and r[0] <= end]
    if not rs:
        return "Working throughout"
    parts = []
    for a, b in rs:
        if a < start:
            parts.append(f"Off until {short(b)}")
        elif a == b:
            parts.append(short(a))
        else:
            parts.append(f"{short(a)} – {short(b)}")
    if parts[0].startswith("Off until"):
        return " · ".join(parts)
    return "Off " + " · ".join(parts)


def intl(phone, region):
    p = phone.strip()
    if p.startswith("+"):
        return p
    digits = p.replace(" ", "")
    if region == "SA" and digits.startswith("0") and len(digits) == 10:
        return f"+27 {digits[1:3]} {digits[3:6]} {digits[6:]}"
    return p


def build(cfg, out_dir):
    start, end = d(cfg["start"]), d(cfg["end"])
    start -= td(days=start.weekday())
    if end.weekday() > 4:
        end -= td(days=end.weekday() - 4)
    else:
        end += td(days=4 - end.weekday())
    hol = {r: {d(k): v for k, v in m.items()} for r, m in cfg.get("holidays", {}).items()}

    groups = []
    for g in cfg["groups"]:
        ppl = []
        for p in g["people"]:
            ppl.append({
                "name": p["name"], "region": p.get("region", "SA"),
                "leave": expand(p.get("leave")), "support": expand(p.get("support")),
                "ls": expand(p.get("leave_support")), "phone": p.get("phone"),
                "note": p.get("note"),
            })
        ppl.sort(key=lambda p: p["name"].lower())
        groups.append((g["name"], ppl))
    people = [p for _, ppl in groups for p in ppl]
    for p in people:
        p["note"] = p["note"] or auto_note(p["leave"] | p["ls"], start, end)
    N = len(people)
    low = cfg.get("low_cover_threshold") or max(1, math.floor(N * 0.4))

    weeks = []
    x = start
    while x <= end:
        weeks.append([x + td(i) for i in range(5)])
        x += td(days=7)

    def phol(p, x):
        return hol.get(p["region"], {}).get(x)

    def state(p, x):
        if phol(p, x):
            return "hol"
        if x in p["ls"]:
            return "ls"
        if x in p["leave"]:
            return "leave"
        if x in p["support"]:
            return "sup"
        return "in"

    def avail(x):
        return [p for p in people if state(p, x) in ("in", "sup")]

    def all_hol(x):
        return all(phol(p, x) for p in people)

    cb = (f"width: {CELL}px; height: {CELL}px; border-radius: 3px; box-sizing: border-box; "
          "display: flex; align-items: center; justify-content: center; flex: none")
    rows = []
    row = [f'<div style="width: {NAME}px; flex: none"></div>']
    for w in weeks:
        row.append(f'<div style="width: {5*CELL+4*GAP}px; flex: none; font-size: 12px; font-weight: 500; color: {NAVY}">w/c {short(w[0])}</div>')
    rows.append(f'<div style="display: flex; gap: {WGAP}px; align-items: flex-end">{"".join(row)}</div>')
    row = [f'<div style="width: {NAME}px; flex: none"></div>']
    for w in weeks:
        cells = [f'<div style="{cb}; flex-direction: column; height: 40px; font-size: 10px; line-height: 1.15; color: {MUTED}"><span>{WDN[x.weekday()][0]}</span><span style="font-size: 13px; font-weight: 600; color: {INK}">{x.day}</span></div>' for x in w]
        row.append(f'<div style="display: flex; gap: {GAP}px; flex: none">{"".join(cells)}</div>')
    rows.append(f'<div style="display: flex; gap: {WGAP}px">{"".join(row)}</div>')

    multi_group = len(groups) > 1
    used_sup = used_ls = False
    for gname, ppl in groups:
        if multi_group:
            rows.append(f'<div style="font-size: 12px; font-weight: 600; color: {NAVY}; padding-top: 14px; padding-bottom: 2px">{gname}</div>')
        for p in ppl:
            row = [f'<div style="width: {NAME}px; flex: none; display: flex; flex-direction: column; justify-content: center; gap: 2px"><span style="font-size: 14px; font-weight: 500; color: {INK}">{p["name"]}</span><span style="font-size: 11px; line-height: 1.3; color: {MUTED}">{p["note"]}</span></div>']
            for w in weeks:
                cells = []
                for x in w:
                    s = state(p, x)
                    if s == "hol":
                        cells.append(f'<div style="{cb}; background: {HOLBG}"></div>')
                    elif s == "leave":
                        cells.append(f'<div style="{cb}; background: {{{{leave}}}}"></div>')
                    elif s == "ls":
                        used_ls = True
                        cells.append(f'<div style="{cb}; background: {{{{leave}}}}; font-size: 10px; font-weight: 600; color: #FFFFFF">S</div>')
                    elif s == "sup":
                        used_sup = True
                        cells.append(f'<div style="{cb}; background: {SUPBG}; border: 1px solid {SUPBD}; font-size: 10px; font-weight: 600; color: {SUPTX}">S</div>')
                    else:
                        cells.append(f'<div style="{cb}; background: {INBG}"></div>')
                row.append(f'<div style="display: flex; gap: {GAP}px; flex: none; align-items: center">{"".join(cells)}</div>')
            rows.append(f'<div style="display: flex; gap: {WGAP}px; min-height: 40px; align-items: center; border-top: 0.5px solid {LINE}; padding-top: 6px">{"".join(row)}</div>')

    row = [f'<div style="width: {NAME}px; flex: none; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 14px; font-weight: 600; color: {NAVY}">Available</span><span style="font-size: 11px; color: {MUTED}">People in, of {N}</span></div>']
    for w in weeks:
        cells = []
        for x in w:
            if all_hol(x):
                cells.append(f'<div style="{cb}; background: {HOLBG}; font-size: 10px; font-weight: 600; color: {HOLTX}">PH</div>')
                continue
            n = len(avail(x))
            if n <= low:
                st = f"{cb}; background: {LOWBG}; border: 1px solid {LOWBD}; color: {LOWTX}; font-weight: 600"
            else:
                st = f"{cb}; background: #FFFFFF; border: 0.5px solid {LINE}; color: {INK}; font-weight: 500"
            cells.append(f'<div style="{st}; font-size: 13px">{n}</div>')
        row.append(f'<div style="display: flex; gap: {GAP}px; flex: none">{"".join(cells)}</div>')
    rows.append(f'<div style="display: flex; gap: {WGAP}px; align-items: center; border-top: 1px solid {NAVY}; padding-top: 10px; margin-top: 4px">{"".join(row)}</div>')
    grid = "\n".join(rows)

    def sw(bg, extra=""):
        return f'<span style="width: 14px; height: 14px; border-radius: 3px; box-sizing: border-box; background: {bg}{extra}"></span>'
    leg = [(sw("{{leave}}"), "On leave"), (sw(INBG), "Working")]
    if used_sup:
        leg.append((sw(SUPBG, f"; border: 1px solid {SUPBD}"), "On support duty (S)"))
    if used_ls:
        leg.append((sw("{{leave}}"), "On leave, on call for support (S)"))
    leg += [(sw(HOLBG), "Public holiday (PH)"), (sw(LOWBG, f"; border: 1px solid {LOWBD}"), f"Low cover ({low} or fewer)")]
    legend = "".join(f'<span style="display: flex; gap: 8px; align-items: center">{a}{b}</span>' for a, b in leg)
    legend = f'<div style="display: flex; gap: 22px; flex-wrap: wrap; align-items: center; font-size: 12px; color: {MUTED}">{legend}</div>'

    def daylist(ds):
        idx = [x.weekday() for x in ds]
        parts, i = [], 0
        while i < len(idx):
            j = i
            while j + 1 < len(idx) and idx[j + 1] == idx[j] + 1:
                j += 1
            parts.append(WDN[idx[i]] if i == j else f"{WDN[idx[i]]}–{WDN[idx[j]]}")
            i = j + 1
        return ", ".join(parts)

    regions = sorted({p["region"] for p in people})
    cards, summary_weeks = [], []
    for w in weeks:
        work = [x for x in w if not all_hol(x)]
        counts = [len(avail(x)) for x in work] or [0]
        lo, hi = min(counts), max(counts)
        summary_weeks.append((w[0], [("PH" if all_hol(x) else len(avail(x))) for x in w]))
        full, part = [], []
        for p in people:
            ins = [x for x in work if state(p, x) in ("in", "sup")]
            if work and len(ins) == len(work):
                full.append(p["name"])
            elif ins:
                part.append(f'{p["name"]} <span style="color: {MUTED}">({daylist(ins)})</span>')
        hols = []
        for x in w:
            names = {}
            for r in regions:
                if hol.get(r, {}).get(x) and any(p["region"] == r for p in people):
                    names.setdefault(hol[r][x], []).append(r)
            for nm, rs in names.items():
                tag = f" ({', '.join(rs)})" if len(regions) > 1 else ""
                hols.append(f"{nm}{tag}, {fmt(x)}")
        rng = f"{lo}" if lo == hi else f"{lo}–{hi}"
        is_low = lo <= low
        badge = (f'<span style="font-size: 12px; font-weight: 600; padding: 3px 8px; border-radius: 3px; '
                 f'background: {LOWBG if is_low else BLUE_LIGHT}; color: {LOWTX if is_low else BLUE_DARK}">{rng} in</span>')
        body = f'<p style="margin: 0; font-size: 12px; line-height: 1.6; color: {INK}"><span style="font-weight: 600">All week:</span> {", ".join(full) if full else "Nobody"}</p>'
        if part:
            body += f'<p style="margin: 0; font-size: 12px; line-height: 1.6; color: {INK}"><span style="font-weight: 600">Part of the week:</span> {"; ".join(part)}</p>'
        if hols:
            body += f'<p style="margin: 0; font-size: 12px; line-height: 1.4; color: {HOLTX}">Public holiday: {"; ".join(hols)}</p>'
        cards.append(f'<div style="border: 0.5px solid {LINE}; border-radius: 10px; padding: 16px; display: flex; flex-direction: column; gap: 8px; background: #FFFFFF; box-shadow: 0 2px 8px rgba(12,70,110,.05)"><div style="display: flex; justify-content: space-between; align-items: center; gap: 8px"><h3 style="margin: 0; font-size: 16px; font-weight: 600; color: {NAVY}">{short(w[0])} – {short(w[4])}</h3>{badge}</div>{body}</div>')

    contacts = ""
    if cfg.get("show_contacts"):
        cols = []
        for gname, ppl in groups:
            items = []
            for p in ppl:
                if p["phone"]:
                    ph = intl(p["phone"], p["region"])
                    val = f'<a href="tel:{ph.replace(" ", "")}" style="font-size: 14px; font-weight: 500; text-decoration: none">{ph}</a>'
                else:
                    val = f'<span style="font-size: 12px; color: {MUTED}">Number to be added</span>'
                items.append(f'<div style="display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 8px 0; border-top: 0.5px solid {LINE}"><span style="font-size: 14px; color: {INK}">{p["name"]}</span>{val}</div>')
            cols.append(f'<div style="background: #FFFFFF; border: 0.5px solid {LINE}; border-radius: 10px; padding: 16px 20px; box-shadow: 0 2px 8px rgba(12,70,110,.05); display: flex; flex-direction: column"><h3 style="margin: 0 0 8px; font-size: 16px; font-weight: 600; color: {NAVY}">{gname}</h3>{"".join(items)}</div>')
        ncol = min(3, len(cols))
        contacts = (f'<section style="display: flex; flex-direction: column; gap: 16px"><h2 style="margin: 0; font-size: 24px; font-weight: 600; color: {NAVY}">Contact numbers</h2>'
                    f'<div style="display: grid; grid-template-columns: repeat({ncol}, 1fr); gap: 16px; align-items: start">{"".join(cols)}</div></section>')

    days = [x for w in weeks for x in w if not all_hol(x)]
    minn = min(len(avail(x)) for x in days)
    minday = [x for x in days if len(avail(x)) == minn][0]
    lows = [x for x in days if len(avail(x)) <= low]

    grid_w = NAME + len(weeks) * (5 * CELL + 4 * GAP) + len(weeks) * WGAP
    W = max(1280, grid_w + 56 + 112 + 20)
    ncards = 4 if W >= 1400 else 3
    grid_h = 60 + 44 + N * 47 + (len(groups) * 34 if multi_group else 0) + 56 + 60 + 56
    card_h = sum(240 for _ in range(math.ceil(len(weeks) / ncards)))
    cont_h = (70 + max(len(ppl) for _, ppl in groups) * 38 + 60) if cfg.get("show_contacts") else 0
    H = 112 + 210 + 32 + grid_h + 32 + cont_h + (32 if cont_h else 0) + 50 + card_h + 40

    title = cfg.get("title", "Festive season cover")
    sub = f"{start.day} {start.strftime('%B %Y')} – {end.day} {end.strftime('%B %Y')} · weekdays only · public holidays marked"
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{cfg["team"]} leave calendar</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:{BLUE}}}a:hover{{color:{NAVY}}}
</style>
</helmet>
<div style="width: {W}px; height: {H}px; box-sizing: border-box; padding: 56px; background: #F4F4F5; font-family: Poppins, Arial, sans-serif; color: {INK}; display: flex; flex-direction: column; gap: 32px">
<header style="display: flex; justify-content: space-between; align-items: flex-end; gap: 40px; padding: 40px 48px; border-radius: 16px; background: linear-gradient(120deg, #2f2e8c 0%, #1678d1 60%, #28a8e8 100%); color: #FFFFFF">
<div style="display: flex; flex-direction: column; gap: 10px">
<span style="font-size: 14px; font-weight: 500; letter-spacing: 0.04em; color: #FFFFFF">Omnisient · {cfg["team"]} leave schedule</span>
<h1 style="margin: 0; font-size: 48px; font-weight: 600; line-height: 1.15; color: #FFFFFF">{title}</h1>
<p style="margin: 0; font-size: 16px; color: #FFFFFF">{sub}</p>
</div>
<div style="display: flex; gap: 12px">
<div style="background: #FFFFFF; border-radius: 10px; padding: 16px 20px; display: flex; flex-direction: column; gap: 4px; min-width: 150px">
<span style="font-size: 12px; color: {MUTED}">Team size</span><span style="font-size: 28px; font-weight: 600; color: {NAVY}">{N}</span></div>
<div style="background: {LOWBG}; border-radius: 10px; padding: 16px 20px; display: flex; flex-direction: column; gap: 4px; min-width: 230px">
<span style="font-size: 12px; color: {LOWTX}">Lowest cover</span><span style="font-size: 28px; font-weight: 600; color: {LOWTX}">{minn} in · {fmt(minday)}</span></div>
</div>
</header>
<section style="background: #FFFFFF; border: 0.5px solid {LINE}; border-radius: 10px; padding: 28px; box-shadow: 0 2px 8px rgba(12,70,110,.05); display: flex; flex-direction: column; gap: 6px">
{grid}
<div style="margin-top: 18px">{legend}</div>
</section>
{contacts}
<section style="display: flex; flex-direction: column; gap: 16px">
<h2 style="margin: 0; font-size: 24px; font-weight: 600; color: {NAVY}">Who’s available, week by week</h2>
<div style="display: grid; grid-template-columns: repeat({ncards}, 1fr); gap: 16px">
{"".join(cards)}
</div>
</section>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"leave":{{"editor":"color","default":"{BLUE}"}},"$preview":{{"width":{W},"height":{H}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{ leave: this.props.leave ?? '{BLUE}' }};
}}
}}
</script>
</body>
</html>'''
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "Main.dc.html").write_text(html)
    canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": date.today().isoformat() + "T08:00:00Z"},
              "title": f'{cfg["team"]} leave calendar – {title}', "launch": {"view": "canvas"},
              "pages": [], "boards": {"Main.dc.html": {"x": 0, "y": 0, "w": W, "h": H, "title": f'{cfg["team"]} leave calendar'}},
              "order": ["Main.dc.html"], "notes": {}, "designSystems": []}
    (out / "canvas.json").write_text(json.dumps(canvas, indent=1))

    print(f"Team size: {N}   Low-cover threshold: {low} or fewer")
    print(f"Lowest cover: {minn} in on {fmt(minday)}")
    print("Low-cover days:")
    for x in lows:
        print(f"  {fmt(x)}: {len(avail(x))} in ({', '.join(p['name'] for p in avail(x))})")
    print("Per week (Mon–Fri):")
    for wk, cs in summary_weeks:
        print(f"  w/c {short(wk)}: {cs}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    build(json.loads(Path(sys.argv[1]).read_text()), sys.argv[2])
