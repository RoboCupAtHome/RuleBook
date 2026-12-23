#!/usr/bin/env python3
"""Validate a task JSON file and write the LaTeX of the whole task.

Usage: python3 task2tex.py task.json [out.tex]

Run it before pdflatex (one Makefile rule per task). Standard library only.
The output uses the macros in task-macros.tex, so the look of every task is
defined in one place.
"""
import json, os, re, sys

REQUIRED = ["id", "title", "description", "main_goals", "optional_goals", "focus", "setup",
            "procedure", "additional_rules", "oc_instructions", "referee_instructions",
            "volunteer_instructions", "scoresheet"]
SETUP_GROUPS = ("locations", "people", "furniture", "objects")
FIXED_BONUS_PCT = 10          # "Outstanding performance": up to 10% of the maximum (rulebook 3.8.3)

def fail(msg):
    sys.exit(f"error: {msg}")

# ---------------------------------------------------------------- validation
def score_ids(sheet):
    ids = {}
    for s in sheet["sections"]:
        for it in s["items"]:
            if "note" in it: continue
            ids[it["id"]] = it
            for sub in it.get("modifiers", []) + it.get("penalties", []):
                ids[sub["id"]] = sub
    return ids

def part_label(p, parts):
    """Printed name of a part, e.g. "Easy Scenario — Missing Information"; also the heading of its scoresheet section."""
    return f"{p['difficulty'].capitalize()} {parts['singular']} — {p['title']}" if p.get("difficulty") else p["title"]

def check_places(places, where):
    """People, furniture and objects: a list of locations, each with its items; one item is never a group."""
    locs = set()
    for p in places:
        loc = p.get("location")
        if not loc: fail(f"{where}: every entry needs a 'location'")
        if loc in locs: fail(f"{where}: location '{loc}' appears twice; put its items together")
        locs.add(loc)
        if not p.get("items"): fail(f"{where}: location '{loc}' has no items")
        names = set()
        for e in p["items"]:
            n = e.get("name")
            if not n: fail(f"{where}: every item in '{loc}' needs a 'name'")
            if n in names: fail(f"{where}: duplicate item '{n}' in '{loc}'; number the items, e.g. '{n} 1' and '{n} 2'")
            names.add(n)

def check_setup(s, where, required=True):
    """The four groups of a setup; a part may leave groups out."""
    for g in SETUP_GROUPS:
        if g not in s:
            if required: fail(f"{where}.{g} is required (use [] if empty)")
            continue
        if not isinstance(s[g], list): fail(f"{where}.{g} must be a list of entries")
    for e in s.get("locations", []):
        if not e.get("name") or not e.get("text"): fail(f"{where}.locations: every entry needs a 'name' and a 'text'")
    for g in ("people", "furniture", "objects"): check_places(s.get(g, []), f"{where}.{g}")

def check_task(t, where="task"):
    """The eleven parts."""
    for k in REQUIRED:
        if k not in t: fail(f"{where}: missing required field '{k}'")
    if not t["main_goals"] or not all(isinstance(g, str) and g.strip() for g in t["main_goals"]): fail(f"{where}: main_goals must be a list with at least one non-empty text")
    if not t["focus"]: fail(f"{where}: focus must have at least one item")
    if not t["procedure"]: fail(f"{where}: procedure must have at least one step")
    check_setup(t["setup"], f"{where}: setup")
    for k in ("oc_instructions", "referee_instructions", "volunteer_instructions"):
        if not all(isinstance(i, str) and i.strip() for i in t[k]): fail(f"{where}: {k} must be a list of texts (put 'when' inside the text)")

def validate(t):
    check_task(t)
    if "max_time_min" not in t["scoresheet"]: fail("scoresheet.max_time_min is required")
    for p in t.get("parts", {}).get("items", []):
        if "setup" in p: check_setup(p["setup"], f"setup of part '{p['id']}'", required=False)
    ids = score_ids(t["scoresheet"])
    for i, it in ids.items():
        if it.get("factor") and (it.get("modifiers") or it.get("penalties")): fail(f"line '{i}' has a factor, so it cannot have modifiers or penalties")
    parts = t.get("parts", {}).get("items", [])
    if "parts" in t and (not t["parts"].get("heading") or not parts): fail("parts needs a heading and at least one item")
    if any(p.get("difficulty") for p in parts) and not t["parts"].get("singular"): fail("parts with a difficulty need 'singular', e.g. Scenario")
    by_id = {p["id"]: p for p in parts}
    if len(by_id) != len(parts): fail("duplicate ids in parts")
    for sec in t["scoresheet"]["sections"]:
        if "part" in sec:
            if sec["part"] not in by_id: fail(f"scoresheet section '{sec['heading']}' refers to unknown part '{sec['part']}'")
            name = part_label(by_id[sec["part"]], t["parts"])
            if sec["heading"] != name: fail(f"scoresheet section '{sec['heading']}' must be named '{name}', like its part")
        if sec.get("shared"):
            n = len(parts) or sum(1 for x in t["scoresheet"]["sections"] if x.get("subtotal"))
            for it in sec["items"]:
                if it.get("maxCount") != n: fail(f"shared line '{it['id']}' must have maxCount {n}, one per scenario")
    for r in t["additional_rules"] + [r for p in parts for r in p.get("additional_rules", [])]:
        for i in r.get("applies_to", []):
            if i not in ids: fail(f"additional rule '{r['title']}' refers to unknown scoresheet id '{i}'")
    if len(ids) != sum(1 for s in t["scoresheet"]["sections"] for it in s["items"] if "note" not in it
                       for _ in [it] + it.get("modifiers", []) + it.get("penalties", [])):
        fail("duplicate ids in the scoresheet")

# ------------------------------------------------------------------- helpers
ESC = {"&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}"}
def tex(s):
    s = re.sub(r"[&%$#_{}]", lambda m: ESC[m.group()], s)
    return s.replace("×", r"$\times$").replace("−", r"$-$")

def entries(lst):
    out = []
    for e in lst:
        out.append(f"\\taskentry{{{tex(e['name'])}}}{{{tex(e['text'])}}}")
    return "\n".join(out)

def block(items, empty="Not applicable in this task."):
    body = entries(items) if items else f"\\item {empty}"
    return "\\begin{taskentries}\n" + body + "\n\\end{taskentries}"

DEFAULT_PLACES = "Kept in their default positions and configuration."

def places_block(places, empty="Not applicable in this task."):
    """People, furniture or objects by location: the location first, then its items."""
    if not places: return block(places, empty)
    out = []
    for p in places:
        lst, loc, note = p["items"], p["location"], p.get("note")
        out.append(f"\\taskentry{{{tex(loc)}}}{{{tex(note or '')}}}\n\\begin{{taskentries}}\n" +
                "\n".join(f"\\item {tex(e['name'])}" + (f": {tex(e['text'])}" if e.get("text") else "") for e in lst) +
                "\n\\end{taskentries}")
    return "\\begin{taskentries}\n" + "\n".join(out) + "\n\\end{taskentries}"

def groups(items):
    if not items: return "None.\n"
    return "\\begin{taskgoals}\n" + "\n".join(f"\\item {tex(i)}" for i in items) + "\n\\end{taskgoals}\n"

def substep(i):
    """One sub-step (2.1); it may have its own steps, numbered 2.1.1, 2.1.2, ..."""
    o = f"\\item \\textbf{{{tex(i['name'])}:}} {tex(i['text'])}" if i.get("name") else f"\\item {tex(i['text'])}"
    if i.get("items"):
        o += "\n\\begin{tasksubsteps}\n" + "\n".join(f"\\item {tex(x['text'])}" for x in i["items"]) + "\n\\end{tasksubsteps}"
    return o

def rules(lst):
    """Numbered rules or steps; a rule or step may have a sub-list ('items'), numbered 2.1, 2.2, ..., and a sub-step its own steps (2.1.1)."""
    out = ["\\begin{taskgoals}"]
    for r in lst:
        out.append(f"\\item \\textbf{{{tex(r['title'])}:}} {tex(r['text'])}" if r.get("title") else f"\\item {tex(r['text'])}")
        if r.get("items"):
            out.append("\\begin{tasksteps}\n" + "\n".join(substep(i) for i in r["items"]) + "\n\\end{tasksteps}")
    return "\n".join(out + ["\\end{taskgoals}\n"])

def render_parts(ps, rulebook):
    """The scenarios or stations of a task. Only what a part has is printed."""
    o = [tex(ps["text"]) + "\n"] if ps.get("text") else []
    lead = lambda name: f"\\par\\medskip\\noindent\\textbf{{{name}:}} "
    for p in ps["items"]:
        o.append(f"\\subsubsection*{{{tex(part_label(p, ps))}}}" if rulebook else f"\\tasksetupgroup{{{tex(part_label(p, ps))}}}")
        if p.get("description"): o.append(tex(p["description"]) + "\n")
        goals = p.get("main_goals") or ([p["goal"]] if p.get("goal") else [])
        if len(goals) == 1: o.append(lead("Goal") + tex(goals[0]) + "\n")
        elif goals: o.append(lead("Goals") + "\n" + groups(goals))
        if p.get("optional_goals"): o.append(lead("Optional goals") + "\n" + groups(p["optional_goals"]))
        if p.get("focus"): o.append(lead("Capabilities tested") + tex(", ".join(p["focus"])) + ".\n")
        su = p.get("setup", {})
        if any(su.get(g) for g in SETUP_GROUPS):
            o.append(lead("Setup"))
            if su.get("locations"): o.append("\\tasksetupgroup{Locations}\n" + block(su["locations"]))
            for g in ("people", "furniture", "objects"):
                if su.get(g): o.append(f"\\tasksetupgroup{{{g.capitalize()}}}\n" + places_block(su[g]))
        if p.get("procedure"): o.append(lead("Procedure") + "\n" + rules(p["procedure"]))
        if p.get("additional_rules"): o.append(lead("Additional rules and remarks") + "\n" + rules(p["additional_rules"]))
        for k, name in (("oc_instructions", "OC instructions"), ("referee_instructions", "Referee instructions"),
                        ("volunteer_instructions", "Volunteer instructions")):
            if p.get(k): o.append(lead(name) + "\n" + groups(p[k]))
    return "\n".join(o)

# ----------------------------------------------------------------- scoresheet
def mult(n, pts, sign):
    p = f"{sign}{pts}"
    return f"{n}$\\times${p}" if n else p

def factor(it):
    """A line whose points are multiplied by a factor defined in the rules (e.g. CCF)."""
    return f"$\\times\\mathrm{{{it['factor']}}}$" if it.get("factor") else ""

def max_points(sheet):
    """Maximum attainable score: sum of the positive lines at their maximum."""
    tot = 0
    for s in sheet["sections"]:
        if s.get("kind") == "penalties": continue
        for it in s["items"]:
            if "note" not in it:
                tot += it["points"] * (it.get("maxCount") or 1)
                for m in it.get("modifiers", []):
                    tot += m["points"] * (m.get("maxCount") or 1)
    return tot

def shared_points(sheet):
    """Points of the lines scored once in every part (sections with 'shared')."""
    return sum(it["points"] for s in sheet["sections"] if s.get("shared") for it in s["items"])

def subtotal(sheet, sec):
    """Maximum of one part, including the shared lines."""
    return max_points({"sections": [sec]}) + shared_points(sheet)

def scoresheet(sh):
    o = [f"The maximum time for this test is {sh['max_time_min']}:00 minutes.\n",
         "\\begin{tasksheet}"]
    for s in sh["sections"]:
        if s["heading"]: o.append(f"\\sheetheading{{{tex(s['heading'])}}}")
        for it in s["items"]:
            if "note" in it:
                o.append(f"\\sheetnote{{{tex(it['note'])}}}")
                continue
            sign = "--" if s.get("kind") == "penalties" else ""
            o.append(f"\\sheetrow{{{tex(it['label'])}}}{{{mult(it.get('maxCount'), it['points'], sign)}{factor(it)}}}")
            for m in it.get("modifiers", []):
                o.append(f"\\sheetsub{{{tex(m['label'])}}}{{{mult(m.get('maxCount'), m['points'], '+')}}}")
            for p in it.get("penalties", []):
                o.append(f"\\sheetsub{{{tex(p['label'])}}}{{{mult(p.get('maxCount'), p['points'], '--')}}}")
        if s.get("subtotal"): o.append(f"\\sheetrow{{\\textbf{{{tex(s['subtotal'])}}}}}{{{subtotal(sh, s)}}}")
    total = max_points(sh)
    if sh.get("special_lines", True):
        o.append("\\sheetheading{Special penalties \\& bonuses}")
        o.append("\\sheetrow{Not attending (see sec.~3.8.1)}{--500}")
        if sh.get("alternative_start_signal"):
            o.append("\\sheetrow{Using alternative start signal (see sec.~3.6.8)}{--100}")
        if sh.get("outstanding", True):
            o.append(f"\\sheetrow{{Outstanding performance (see sec.~3.8.3)}}{{{total * FIXED_BONUS_PCT // 100}}}")
    if sh.get("show_total", True):
        o.append(f"\\sheettotal{{Total score (excluding special penalties \\& standard bonuses)}}{{{total}}}")
    o.append("\\end{tasksheet}")
    return "\n".join(o) + "\n"

# --------------------------------------------------------------------- render
def render(t, rulebook=None):
    """rulebook=DIR: real headings and labels, no scoresheet table (the scorelist
    file in DIR is included instead). None: the macros of task-macros.tex."""
    s, o = t["setup"], []
    if rulebook:
        o.append(f"\\{t.get('level', 'section')}{{{tex(t['title'])}}}" + (f"\\label{{{t['label']}}}" if t.get("label") else ""))
        field = lambda name: f"\\subsection*{{{name}}}"
    else:
        o.append(f"\\begin{{taskblock}}{{{tex(t['title'])}}}")
        field = lambda name: f"\\taskfield{{{name}}}"
    if t.get("notice"):
        o.append("\\noindent\\fcolorbox{red}{white}{\\parbox{\\dimexpr\\linewidth-2\\fboxsep-2\\fboxrule\\relax}{" + tex(t["notice"]) + "}}\n\\medskip\n")
    o.append(field("Description") + f"\n{tex(t['description'])}\n")
    o.append(field("Main goals") + "\n\\begin{taskgoals}\n" + "\n".join(f"\\item {tex(g)}" for g in t["main_goals"]) + "\n\\end{taskgoals}\n")
    o.append(field("Optional goals"))
    o.append(("\\begin{taskgoals}\n" + "\n".join(f"\\item {tex(g)}" for g in t["optional_goals"]) + "\n\\end{taskgoals}\n")
             if t["optional_goals"] else "None.\n")
    o.append(field("Focus") + "\n" + tex(", ".join(f if i == 0 else f[0].lower() + f[1:] for i, f in enumerate(t["focus"]))) + ".\n")
    o.append(field("Setup"))
    o.append("\\tasksetupgroup{Locations}")
    o.append(block(s["locations"]))
    o.append("\\tasksetupgroup{People}\n" + places_block(s["people"]))
    o.append("\\tasksetupgroup{Furniture}\n" + places_block(s["furniture"], DEFAULT_PLACES))
    o.append("\\tasksetupgroup{Objects}\n" + places_block(s["objects"], DEFAULT_PLACES))
    if t.get("parts"): o.append(field(tex(t["parts"]["heading"])) + "\n" + render_parts(t["parts"], rulebook))
    o.append(field("Procedure") + "\n" + rules(t["procedure"]))
    o.append(field("Additional rules and remarks") + "\n" + (rules(t["additional_rules"]) if t["additional_rules"] else "None.\n"))
    o.append(field("OC instructions") + "\n" + groups(t["oc_instructions"]))
    o.append(field("Referee instructions") + "\n" + groups(t["referee_instructions"]))
    o.append(field("Volunteer instructions") + "\n" + groups(t["volunteer_instructions"]))
    if rulebook:
        o.append("\\subsection*{Score sheet}\n" + f"\\input{{{rulebook}/{t['id']}_scorelist}}")
    else:
        o.append("\\Needspace{40\\baselineskip}\n\\taskfield{Scoresheet}\n" + scoresheet(t["scoresheet"]))
        o.append("\\end{taskblock}")
    return "\n".join(o) + "\n"

def scorelist(t):
    """The same scoresheet in the rulebook's own scorelist macros (setup/macros_scoresheets.tex)."""
    sh = t["scoresheet"]
    opts = []
    if not sh.get("alternative_start_signal"): opts.append("startbutton=false")
    opts.append(f"timelimit={sh['max_time_min']}")
    if not sh.get("special_lines", True): opts += ["attempts=1", "outstanding=False", "continue=False", "specialpenbonus=False"]
    if sh.get("breakable"): opts.append("breakable=true")
    n = lambda it: f"[{it['maxCount']}]" if it.get("maxCount") else ""
    o = []
    if any(it.get("factor") for s in sh["sections"] for it in s["items"]):
        # points times a factor: printed as a product, counted in the maximum with the factor at 1
        o += ["\\makeatletter", "\\providecommand{\\scorefactoritem}[4][1]{%",
              "\t\\addtocounter{currTestScore}{\\numexpr#2*#1\\relax}\\addtocounter{currSectionScore}{\\numexpr#2*#1\\relax}%",
              "\t\\@scoreitem[#1]{$#2\\times\\mathrm{#3}$}{#4}%", "}", "\\makeatother"]
    o.append(f"\\begin{{scorelist}}[{','.join(opts)}]")
    for s in sh["sections"]:
        if s["heading"]: o.append(f"\t\\scoreheading{{{tex(s['heading'])}}}")
        for it in s["items"]:
            if "note" in it:
                o.append(f"\t\\scoreitem{{0}}{{{tex(it['note'])}}}"); continue
            if it.get("factor"):
                o.append(f"\t\\scorefactoritem{n(it)}{{{it['points']}}}{{{it['factor']}}}{{{tex(it['label'])}}}")
                continue
            cmd = "penaltyitem" if s.get("kind") == "penalties" else "scoreitem"
            o.append(f"\t\\{cmd}{n(it)}{{{it['points']}}}{{{tex(it['label'])}}}")
            for m in it.get("modifiers", []): o.append(f"\t\t\\scoremod{n(m)}{{{m['points']}}}{{{tex(m['label'])}}}")
            for q in it.get("penalties", []): o.append(f"\t\t\\scorepen{n(q)}{{{q['points']}}}{{{tex(q['label'])}}}")
        if s.get("subtotal"): o.append(f"\t\\scoresubtotal[{shared_points(sh)}]{{\\textbf{{{tex(s['subtotal'])}}}}}")
    o.append("\\end{scorelist}")
    if sh.get("referee_note"):
        o.append("\n\\ifShortScoresheet{}{\n\t\\textbf{Referee Information:}\n\t" + tex(sh["referee_note"]) + "\n}%")
    return "\n".join(o) + "\n"

if __name__ == "__main__":
    # task2tex.py task.json [out.tex]            whole task with the proposal's macros
    # task2tex.py --rulebook task.json OUT_DIR   OUT_DIR/<id>.tex and OUT_DIR/<id>_scorelist.tex
    args = sys.argv[1:]
    if not args: sys.exit(__doc__)
    if args[0] == "--rulebook":
        t = json.load(open(args[1], encoding="utf8")); validate(t)
        d = args[2].rstrip("/")
        os.makedirs(d, exist_ok=True)
        open(f"{d}/{t['id']}.tex", "w", encoding="utf8").write(render(t, rulebook=d))
        open(f"{d}/{t['id']}_scorelist.tex", "w", encoding="utf8").write(scorelist(t))
    else:
        t = json.load(open(args[0], encoding="utf8")); validate(t)
        out = render(t)
        if len(args) > 1: open(args[1], "w", encoding="utf8").write(out)
        else: print(out)
