#!/usr/bin/env python3
"""dsa.py - one-step save/revise flow for C++ DSA practice (stdlib only).

Commands:
  dsa save [link] [--title ".."] [--step ..] [--tag I|H|S] [--diff E|M|H]
                  [--time N] [--pattern ".."] [--file path.cpp] [--keep] [--no-push]
      link is optional (omit it for problems solved while watching a lecture).
      Paste the full problem statement into scratch/problem.md; on save it is
      cleaned up and stored in the solution's notes.md.
  dsa note [link] [--title ".."] [--topic ..] [--time N]
                  [--file path.md] [--keep] [--no-push]
      Save tutorial / lecture notes (e.g. learning C++ STL). Paste the notes
      into scratch/note.md. Stored under notes/<topic>/ and committed, but
      logged as a note so it never counts as a solved problem.
  dsa push                 push commits queued while offline
  dsa revise "<slug>" --tag I|H|S --time N
  dsa due                  problems due for spaced revision
  dsa status               streak, weekly solves by tag, totals, due count
"""
import argparse
import csv
import json
import re
import shutil
import subprocess
import sys
import urllib.request
from datetime import date, timedelta
from pathlib import Path

REPO = Path(__file__).resolve().parent
SCRATCH = REPO / "scratch"
STATEMENT = SCRATCH / "problem.md"
NOTE_SRC = SCRATCH / "note.md"
PROBLEMS = REPO / "problems"
NOTES = REPO / "notes"
TEMPLATE = REPO / "template" / "main.cpp"
LOG = REPO / "log" / "dsa_log.csv"
README = REPO / "README.md"
CSV_COLS = ["date", "type", "step", "slug", "title",
            "difficulty", "tag", "minutes", "link", "next_due"]
OFFSETS = [3, 10, 30]          # spaced-revision schedule, days from solve date
DIFF_MAP = {"Easy": "E", "Medium": "M", "Hard": "H"}
STATS_START = "<!-- STATS:START -->"
STATS_END = "<!-- STATS:END -->"


# ---------- small helpers ----------------------------------------------------
def today():
    return date.today()


def iso(d):
    return d.isoformat()


def ask(prompt, default=""):
    try:
        v = input(f"  {prompt} [{default}]: ").strip()
    except EOFError:
        v = ""
    return v or default


def prettify(slug):
    return re.sub(r"[-_]+", " ", slug).strip().title()


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")


def statement_title(text):
    """First meaningful line of a pasted statement, used as a title guess."""
    for line in (text or "").splitlines():
        t = re.sub(r"^\d+\.\s*", "", line.strip().lstrip("#").strip())
        if t:
            return t[:80]
    return ""


def clean_statement(text):
    """Tidy a pasted problem statement: normalise newlines, trim trailing
    spaces, and collapse runs of blank lines down to one."""
    text = (text or "").replace("\r\n", "\n").replace("\r", "\n")
    out, blank = [], 0
    for ln in text.split("\n"):
        ln = ln.rstrip()
        if ln == "":
            blank += 1
            if blank > 1:
                continue
        else:
            blank = 0
        out.append(ln)
    return "\n".join(out).strip()


def git(args, **kw):
    return subprocess.run(["git", *args], cwd=str(REPO),
                          capture_output=True, text=True, **kw)


# ---------- CSV ---------------------------------------------------------------
def read_log():
    if not LOG.exists():
        return []
    with LOG.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def append_log(row):
    exists = LOG.exists()
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLS)
        if not exists:
            w.writeheader()
        w.writerow(row)


def rewrite_log(rows):
    with LOG.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLS)
        w.writeheader()
        w.writerows(rows)


# ---------- link parsing ------------------------------------------------------
def lc_graphql(slug):
    """Best-effort LeetCode query. Returns dict or None; never raises."""
    q = ("query q($t:String!){question(titleSlug:$t){"
         "questionFrontendId title difficulty topicTags{slug}}}")
    body = json.dumps({"query": q, "variables": {"titleSlug": slug}}).encode()
    req = urllib.request.Request(
        "https://leetcode.com/graphql", data=body,
        headers={"Content-Type": "application/json",
                 "User-Agent": "Mozilla/5.0", "Referer": "https://leetcode.com"})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return json.load(r)["data"]["question"]
    except Exception:
        return None


def parse_link(link):
    info = {"slug": None, "title": None, "number": None,
            "difficulty": None, "tags": []}
    if not link:
        return info
    m = re.search(r"leetcode\.com/problems/([a-z0-9-]+)", link)
    if m:
        info["slug"] = m.group(1)
        data = lc_graphql(info["slug"])
        if data:
            info["number"] = data.get("questionFrontendId")
            info["title"] = data.get("title")
            info["difficulty"] = DIFF_MAP.get(data.get("difficulty") or "")
            info["tags"] = [t["slug"] for t in data.get("topicTags") or []]
        if not info["title"]:
            info["title"] = prettify(info["slug"])
    else:
        seg = link.rstrip("/").split("/")[-1].split("?")[0].split("#")[0]
        info["slug"] = re.sub(r"[^a-z0-9]+", "-", seg.lower()).strip("-") or "problem"
        info["title"] = prettify(seg)
    return info


# ---------- revision schedule -------------------------------------------------
def next_due(solve_date, orig_min, revisions):
    """revisions: list of (tag, minutes). Return next due date or None (retired)."""
    if len(revisions) >= 2:
        last2 = revisions[-2:]
        try:
            fast = all(t == "I" and int(m) <= 0.6 * int(orig_min) for t, m in last2)
        except ValueError:
            fast = False
        if fast:
            return None
    stage = len(revisions)
    if stage >= len(OFFSETS):
        return None
    return solve_date + timedelta(days=OFFSETS[stage])


# ---------- README generation -------------------------------------------------
def streak(dates):
    s = set(dates)
    if not s:
        return 0
    d = today()
    if d not in s:
        d -= timedelta(days=1)
        if d not in s:
            return 0
    n = 0
    while d in s:
        n += 1
        d -= timedelta(days=1)
    return n


def regen_readme():
    rows = read_log()
    solves = [r for r in rows if r["type"] == "solve"]
    notes = [r for r in rows if r["type"] == "note"]
    total = len(solves)
    split = {t: sum(1 for r in solves if r["tag"] == t) for t in ("I", "H", "S")}
    try:
        all_dates = {date.fromisoformat(r["date"]) for r in rows if r["date"]}
    except ValueError:
        all_dates = set()
    cur = streak(all_dates)

    lines = [STATS_START,
             f"**Total solved:** {total}  |  "
             f"**Independent:** {split['I']}  **Hint:** {split['H']}  "
             f"**Solution:** {split['S']}  |  **Notes:** {len(notes)}  |  "
             f"**Current streak:** {cur} day(s)",
             ""]
    by_step = {}
    for r in solves:
        by_step.setdefault(r["step"], []).append(r)
    for step in sorted(by_step):
        lines.append(f"### {step}")
        lines.append("| # | Problem | Difficulty | Tag | Date | Solution |")
        lines.append("| - | ------- | ---------- | --- | ---- | -------- |")
        for i, r in enumerate(sorted(by_step[step], key=lambda x: x["date"]), 1):
            sol = f"problems/{step}/{r['slug']}/solution.cpp"
            name = f"[{r['title']}]({r['link']})" if r['link'] else r['title']
            lines.append(f"| {i} | {name} | {r['difficulty']} "
                         f"| {r['tag']} | {r['date']} | [cpp]({sol}) |")
        lines.append("")
    if notes:
        by_topic = {}
        for r in notes:
            by_topic.setdefault(r["step"], []).append(r)
        lines.append("### Tutorial notes")
        lines.append("| Topic | Note | Date | Link |")
        lines.append("| ----- | ---- | ---- | ---- |")
        for topic in sorted(by_topic):
            for r in sorted(by_topic[topic], key=lambda x: x["date"]):
                fname = r["slug"]
                prefix = f"note-{r['step']}-"
                if fname.startswith(prefix):
                    fname = fname[len(prefix):]
                path = f"notes/{r['step']}/{fname}/notes.md"
                link = f"[source]({r['link']})" if r["link"] else "-"
                lines.append(f"| {topic} | [{r['title']}]({path}) "
                             f"| {r['date']} | {link} |")
        lines.append("")
    lines.append(STATS_END)
    block = "\n".join(lines)

    text = README.read_text(encoding="utf-8") if README.exists() else ""
    if STATS_START in text and STATS_END in text:
        pre = text.split(STATS_START)[0]
        post = text.split(STATS_END, 1)[1]
        text = pre + block + post
    else:
        text = (text.rstrip() + "\n\n" if text else "") + block + "\n"
    README.write_text(text, encoding="utf-8")


# ---------- commands ----------------------------------------------------------
def commit_and_push(paths, message, no_push):
    for p in paths:
        git(["add", "--", p])
    st = git(["status", "--porcelain"])
    if not st.stdout.strip():
        print("  nothing to commit (no changes).")
        return
    c = git(["commit", "-m", message])
    if c.returncode != 0:
        print("  commit failed:\n" + (c.stderr or c.stdout))
        sys.exit(1)
    print(f"  committed: {message}")
    if no_push:
        print("  --no-push set; not pushing.")
        return
    push_now()


def push_now():
    p = git(["push"])
    if p.returncode == 0:
        print("  pushed to remote.")
    else:
        print("  push failed (offline?). Commit is saved locally; "
              "run `dsa push` when online.")


def cmd_save(a):
    # 1. source
    if a.file:
        src = Path(a.file)
        if not src.exists():
            sys.exit(f"--file not found: {src}")
        code = src.read_text(encoding="utf-8")
        inp = out = None
    else:
        sc = SCRATCH / "demo.cpp"
        if not sc.exists():
            sys.exit("scratch/demo.cpp not found.")
        code = sc.read_text(encoding="utf-8")
        ip, op = SCRATCH / "input.txt", SCRATCH / "output.txt"
        inp = ip.read_text(encoding="utf-8") if ip.exists() else None
        out = op.read_text(encoding="utf-8") if op.exists() else None

    # 2. problem statement (optional paste in scratch/problem.md)
    statement = ""
    if STATEMENT.exists():
        statement = clean_statement(STATEMENT.read_text(encoding="utf-8"))

    # 3. link / title (link is optional, e.g. problems from a lecture)
    info = parse_link(a.link)
    if not info["slug"]:
        default_title = a.title or statement_title(statement)
        title = ask("problem title", default_title)
        if not title:
            title = "untitled-" + iso(today())
        info["title"] = title
        info["slug"] = slugify(title) or "untitled"
    elif a.title:
        info["title"] = a.title
    print(f"  problem: {info['title']}  (slug: {info['slug']})")

    # 3. prompts for anything missing
    step = a.step or ask("step (e.g. arrays, binary-search)", "misc")
    step = re.sub(r"[^a-z0-9]+", "-", step.lower()).strip("-") or "misc"
    tag = a.tag or ask("tag I=independent H=hint S=solution", "I").upper()
    diff = a.diff or info["difficulty"] or ask("difficulty E/M/H", "M").upper()
    minutes = a.time or ask("minutes spent", "0")
    pattern = a.pattern if a.pattern is not None else ask("pattern", "")

    # 4. destination
    if info["number"]:
        folder = f"{int(info['number']):04d}-{info['slug']}"
    else:
        folder = info["slug"]
    dest = PROBLEMS / step / folder
    if dest.exists():
        choice = ask(f"{dest.relative_to(REPO)} exists. (o)verwrite / (2) save as -2",
                     "o").lower()
        if choice.startswith("2"):
            dest = PROBLEMS / step / (folder + "-2")
            folder = folder + "-2"
    dest.mkdir(parents=True, exist_ok=True)

    (dest / "solution.cpp").write_text(code, encoding="utf-8")
    if inp is not None:
        (dest / "input.txt").write_text(inp, encoding="utf-8")
    if out is not None:
        (dest / "output.txt").write_text(out, encoding="utf-8")

    # 5. notes.md
    link_line = a.link if a.link else "(none)"
    stmt_section = f"## Problem\n{statement}\n\n" if statement else ""
    (dest / "notes.md").write_text(
        f"# {info['title']}\n\n"
        f"- Link: {link_line}\n- Step: {step}\n- Difficulty: {diff}\n"
        f"- Tag: {tag}\n- Minutes: {minutes}\n- Date: {iso(today())}\n\n"
        f"{stmt_section}"
        f"## Pattern\n{pattern}\n\n"
        f"## Approach (brute -> better -> optimal)\n\n"
        f"## Complexity\n", encoding="utf-8")

    # 6. log row
    nd = next_due(today(), minutes, []) if tag in ("H", "S") else None
    append_log({"date": iso(today()), "type": "solve", "step": step,
                "slug": folder, "title": info["title"], "difficulty": diff,
                "tag": tag, "minutes": minutes, "link": a.link,
                "next_due": iso(nd) if nd else ""})

    # 7. README
    regen_readme()

    # 8. reset scratch
    if not a.file and not a.keep:
        shutil.copy(TEMPLATE, SCRATCH / "demo.cpp")
        (SCRATCH / "input.txt").write_text("", encoding="utf-8")
        (SCRATCH / "output.txt").write_text("", encoding="utf-8")
        STATEMENT.write_text("", encoding="utf-8")
        print("  scratch reset to template.")

    # 9. git
    msg = f"solve({step}): {info['title']} [{tag}, {diff}, {minutes}m]"
    rel = str((dest).relative_to(REPO)).replace("\\", "/")
    commit_and_push([rel, "log/dsa_log.csv", "README.md"], msg, a.no_push)

    # 10. report
    print(f"  saved: {dest.relative_to(REPO)}")
    print_streak_and_week()


def cmd_note(a):
    # 1. note body (paste into scratch/note.md, or pass --file)
    if a.file:
        src = Path(a.file)
        if not src.exists():
            sys.exit(f"--file not found: {src}")
        body = src.read_text(encoding="utf-8")
    elif NOTE_SRC.exists():
        body = NOTE_SRC.read_text(encoding="utf-8")
    else:
        body = ""
    body = clean_statement(body)

    # 2. title / topic
    default_title = a.title or statement_title(body)
    title = default_title or ask("note title", "")
    if not title:
        title = "note-" + iso(today())
    slug = slugify(title) or "note"
    topic = a.topic or ask("topic (e.g. cpp-stl, recursion-theory)", "misc")
    topic = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-") or "misc"
    minutes = a.time or ask("minutes spent", "0")
    print(f"  note: {title}  (topic: {topic})")

    # 3. destination -- a folder per note, so the code I wrote while learning
    #    lives next to the notes (mirrors the problems/ layout).
    folder = slug
    dest = NOTES / topic / folder
    if dest.exists():
        choice = ask(f"{dest.relative_to(REPO)} exists. "
                     "(o)verwrite / (2) save as -2", "o").lower()
        if choice.startswith("2"):
            folder = slug + "-2"
            dest = NOTES / topic / folder
    dest.mkdir(parents=True, exist_ok=True)

    link_line = a.link if a.link else "(none)"
    header = (f"# {title}\n\n"
              f"- Topic: {topic}\n- Link: {link_line}\n"
              f"- Minutes: {minutes}\n- Date: {iso(today())}\n\n")
    content = body if body else "## Notes\n"
    if not content.endswith("\n"):
        content += "\n"
    (dest / "notes.md").write_text(header + content, encoding="utf-8")

    # 4. the code I wrote while following along (scratch/demo.cpp + its i/o),
    #    saved only if demo.cpp actually has work in it (not the bare template).
    saved_code = False
    tmpl = TEMPLATE.read_text(encoding="utf-8").strip() if TEMPLATE.exists() else ""
    sc = SCRATCH / "demo.cpp"
    if sc.exists():
        code = sc.read_text(encoding="utf-8")
        if code.strip() and code.strip() != tmpl:
            (dest / "code.cpp").write_text(code, encoding="utf-8")
            saved_code = True
            for name in ("input.txt", "output.txt"):
                f = SCRATCH / name
                if f.exists() and f.read_text(encoding="utf-8").strip():
                    (dest / name).write_text(
                        f.read_text(encoding="utf-8"), encoding="utf-8")

    # 5. log row (type=note -> never counts as a solve)
    append_log({"date": iso(today()), "type": "note", "step": topic,
                "slug": f"note-{topic}-{folder}", "title": title,
                "difficulty": "", "tag": "", "minutes": minutes,
                "link": a.link, "next_due": ""})

    # 6. README
    regen_readme()

    # 7. reset scratch (note + the code I just saved), unless --keep
    if not a.keep:
        if not a.file:
            NOTE_SRC.write_text("", encoding="utf-8")
        if saved_code:
            shutil.copy(TEMPLATE, SCRATCH / "demo.cpp")
            (SCRATCH / "input.txt").write_text("", encoding="utf-8")
            (SCRATCH / "output.txt").write_text("", encoding="utf-8")
        print("  scratch reset.")

    # 8. git
    msg = f"note({topic}): {title} [{minutes}m]"
    rel = str(dest.relative_to(REPO)).replace("\\", "/")
    commit_and_push([rel, "log/dsa_log.csv", "README.md"], msg, a.no_push)
    extra = "  (+ code.cpp)" if saved_code else ""
    print(f"  saved note: {dest.relative_to(REPO)}{extra}")


def cmd_push(a):
    push_now()


def cmd_revise(a):
    rows = read_log()
    solve = next((r for r in rows if r["type"] == "solve"
                  and a.slug in r["slug"]), None)
    if not solve:
        sys.exit(f"no solved problem matching '{a.slug}'.")
    revs = [(r["tag"], r["minutes"]) for r in rows
            if r["type"] == "revision" and r["slug"] == solve["slug"]]
    revs.append((a.tag.upper(), str(a.time)))
    try:
        sdate = date.fromisoformat(solve["date"])
    except ValueError:
        sdate = today()
    nd = next_due(sdate, solve["minutes"], revs)
    row = {"date": iso(today()), "type": "revision", "step": solve["step"],
           "slug": solve["slug"], "title": solve["title"],
           "difficulty": solve["difficulty"], "tag": a.tag.upper(),
           "minutes": str(a.time), "link": solve["link"],
           "next_due": iso(nd) if nd else ""}
    append_log(row)
    regen_readme()
    status = "retired" if nd is None else f"next due {iso(nd)}"
    print(f"  revision logged for {solve['title']} ({status}).")
    msg = f"revise({solve['step']}): {solve['title']} [{a.tag.upper()}, {a.time}m]"
    commit_and_push(["log/dsa_log.csv", "README.md"], msg, False)


def cmd_due(a):
    rows = read_log()
    latest = {}
    for r in rows:
        latest[r["slug"]] = r          # last row per slug wins
    out = []
    for r in latest.values():
        if r["next_due"]:
            try:
                d = date.fromisoformat(r["next_due"])
            except ValueError:
                continue
            if d <= today():
                out.append((d, r))
    if not out:
        print("  nothing due for revision. ")
        return
    print("  Due for revision:")
    for d, r in sorted(out):
        print(f"   - {r['title']}  (step {r['step']}, due {iso(d)}, "
              f"tag {r['tag']})")


def week_start():
    t = today()
    return t - timedelta(days=t.weekday())


def print_streak_and_week():
    rows = read_log()
    try:
        all_dates = {date.fromisoformat(r["date"]) for r in rows if r["date"]}
    except ValueError:
        all_dates = set()
    ws = week_start()
    wk = [r for r in rows if r["type"] == "solve"
          and r["date"] and date.fromisoformat(r["date"]) >= ws]
    indep = sum(1 for r in wk if r["tag"] == "I")
    print(f"  streak: {streak(all_dates)} day(s)  |  "
          f"independent solves this week: {indep}")


def cmd_status(a):
    rows = read_log()
    solves = [r for r in rows if r["type"] == "solve"]
    notes = [r for r in rows if r["type"] == "note"]
    try:
        all_dates = {date.fromisoformat(r["date"]) for r in rows if r["date"]}
    except ValueError:
        all_dates = set()
    ws = week_start()
    wk = [r for r in solves if r["date"] and date.fromisoformat(r["date"]) >= ws]
    by_tag = {t: sum(1 for r in wk if r["tag"] == t) for t in ("I", "H", "S")}
    due = sum(1 for r in {x["slug"]: x for x in rows}.values()
              if r["next_due"] and date.fromisoformat(r["next_due"]) <= today())
    print(f"  current streak : {streak(all_dates)} day(s)")
    print(f"  total solved   : {len(solves)}")
    print(f"  tutorial notes : {len(notes)}")
    print(f"  this week      : {by_tag['I']} I / {by_tag['H']} H / {by_tag['S']} S"
          f"   (target: 28 independent)")
    print(f"  revisions due  : {due}")


# ---------- argparse ----------------------------------------------------------
def build_parser():
    p = argparse.ArgumentParser(prog="dsa", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("save", help="save the current scratch solution")
    s.add_argument("link", nargs="?", default="")
    s.add_argument("--title")
    s.add_argument("--step")
    s.add_argument("--tag", choices=["I", "H", "S", "i", "h", "s"])
    s.add_argument("--diff", choices=["E", "M", "H", "e", "m", "h"])
    s.add_argument("--time")
    s.add_argument("--pattern")
    s.add_argument("--file")
    s.add_argument("--keep", action="store_true")
    s.add_argument("--no-push", action="store_true")
    s.set_defaults(func=cmd_save)

    n = sub.add_parser("note", help="save tutorial / lecture notes (not a solve)")
    n.add_argument("link", nargs="?", default="")
    n.add_argument("--title")
    n.add_argument("--topic")
    n.add_argument("--time")
    n.add_argument("--file")
    n.add_argument("--keep", action="store_true")
    n.add_argument("--no-push", action="store_true")
    n.set_defaults(func=cmd_note)

    sub.add_parser("push", help="push queued commits").set_defaults(func=cmd_push)

    r = sub.add_parser("revise", help="log a re-solve")
    r.add_argument("slug")
    r.add_argument("--tag", required=True, choices=["I", "H", "S", "i", "h", "s"])
    r.add_argument("--time", required=True)
    r.set_defaults(func=cmd_revise)

    sub.add_parser("due", help="problems due for revision").set_defaults(func=cmd_due)
    sub.add_parser("status", help="progress summary").set_defaults(func=cmd_status)
    return p


def main():
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
