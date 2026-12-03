#!/usr/bin/env python3
"""
Generates a static, read-only snapshot of the TaskNotes Kanban board
(content/kanban-default.base) and splices it into content/01 Task View.md,
between two marker comments, leaving the rest of that file untouched.

Run from the repo root:  python3 scripts/build_task_board.py

Reads:
  - TaskNotes/Tasks/*.md            (one note per task, TaskNotes plugin format)
  - .obsidian/plugins/tasknotes/data.json   (status/priority colors & order)
  - content/01 Task View.md         (must already contain both markers below)

Writes:
  - content/01 Task View.md         (only the text between the markers is replaced;
                                     everything else in the file is preserved byte-for-byte)

This does not make the board editable on the website — it's a point-in-time
picture that regenerates every time this script runs (wired into the GitHub
Actions deploy workflow, so it refreshes on every push). It is NOT a separate
page: the old standalone "20 Live Task Board.md" page has been retired — see
archive/legacy-wiki-content/content/ for its last snapshot.

Safety: this script refuses to run (exits non-zero, no file written) if the
begin/end markers are missing, duplicated, or out of order in the target
file. It never falls back to overwriting the whole document.
"""
import json
import os
import re
import sys
from datetime import datetime, date, timedelta

REPO_ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
TASKS_DIR = os.path.join(REPO_ROOT, "TaskNotes", "Tasks")
TASKNOTES_CONFIG = os.path.join(REPO_ROOT, ".obsidian", "plugins", "tasknotes", "data.json")
TARGET_PATH = os.path.join(REPO_ROOT, "content", "01 Task View.md")
BEGIN_MARKER = "<!-- BEGIN GENERATED DEVELOPMENT TASK BOARD -->"
END_MARKER = "<!-- END GENERATED DEVELOPMENT TASK BOARD -->"


def parse_frontmatter(text):
    """Minimal YAML frontmatter parser for the flat TaskNotes schema
    (strings, dates, and simple one-level '- item' array blocks)."""
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.DOTALL)
    if not m:
        return {}, text
    fm_text, body = m.group(1), m.group(2)
    data = {}
    lines = fm_text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.strip().startswith("#"):
            i += 1
            continue
        kv = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", line)
        if kv:
            key, val = kv.group(1), kv.group(2).strip()
            if val == "":
                # Possible block list on following indented lines
                items = []
                j = i + 1
                while j < len(lines) and re.match(r"^\s*-\s*", lines[j]):
                    items.append(re.match(r"^\s*-\s*(.*)$", lines[j]).group(1).strip())
                    j += 1
                if items:
                    data[key] = items
                    i = j
                    continue
                else:
                    data[key] = None
            else:
                # strip surrounding quotes if present
                if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
                    val = val[1:-1]
                data[key] = val
        i += 1
    return data, body.strip()


# Used when the Obsidian plugin config is not committed (e.g. in CI).
DEFAULT_CONFIG = {
    "customStatuses": [
        {"value": "none", "label": "None", "color": "#808080", "order": 0},
        {"value": "open", "label": "Open", "color": "#808080", "order": 1},
        {"value": "in-progress", "label": "In progress", "color": "#0066cc", "order": 2},
        {"value": "done", "label": "Done", "color": "#00aa00", "order": 3},
    ],
    "customPriorities": [
        {"value": "normal", "label": "Normal", "color": "#808080"},
        {"value": "high", "label": "High", "color": "#ff8800"},
    ],
}


def load_tasknotes_config(path):
    if os.path.exists(path):
        with open(path) as f:
            cfg = json.load(f)
    else:
        print(f"warning: {path} not found, using default statuses/priorities", file=sys.stderr)
        cfg = DEFAULT_CONFIG
    statuses = sorted(cfg.get("customStatuses", []), key=lambda s: s.get("order", 0))
    priorities = {p["value"]: p for p in cfg.get("customPriorities", [])}
    return {
        "statuses": statuses,
        "priorities": priorities,
        "task_tag": cfg.get("taskTag", "task"),
        "hide_identifying_tags": cfg.get("hideIdentifyingTagsInCards", False),
    }


def relative_date_label(d: date, today: date, completed: bool = False):
    if d is None:
        return ""
    delta = (d - today).days
    if delta == 0:
        return "Today"
    if delta == 1:
        return "Tomorrow"
    if delta == -1:
        return "Yesterday"
    if delta < -1:
        n = -delta
        return f"{n} day{'s' if n != 1 else ''} ago" + ("" if completed else " (overdue)")
    if 0 < delta <= 7:
        return d.strftime("%a")
    return d.strftime("%b %-d") if os.name != "nt" else d.strftime("%b %d").replace(" 0", " ")


def parse_date(s):
    if not s:
        return None
    s = s.strip()
    try:
        return datetime.strptime(s[:10], "%Y-%m-%d").date()
    except ValueError:
        return None


def load_tasks(tasks_dir, task_tag):
    tasks = []
    if not os.path.isdir(tasks_dir):
        return tasks
    for name in sorted(os.listdir(tasks_dir)):
        if not name.endswith(".md"):
            continue
        path = os.path.join(tasks_dir, name)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        fm, body = parse_frontmatter(text)
        tags = fm.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]
        if task_tag not in tags:
            continue
        title = fm.get("title") or os.path.splitext(name)[0]
        tasks.append({
            "title": title,
            "status": fm.get("status", "none"),
            "priority": fm.get("priority", "none"),
            "due": parse_date(fm.get("due")),
            "scheduled": parse_date(fm.get("scheduled")),
            "tags": [t for t in tags if t != task_tag],
            "body": body,
            "order_key": fm.get("tasknotes_manual_order", ""),
        })
    return tasks


def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def render_board(tasks, config, today):
    statuses = config["statuses"]
    priorities = config["priorities"]
    by_status = {s["value"]: [] for s in statuses}
    for t in tasks:
        by_status.setdefault(t["status"], [])
        by_status[t["status"]].append(t)
    for v in by_status.values():
        v.sort(key=lambda t: t["order_key"], reverse=True)

    status_icon = {
        "none": "&#9676;",       # dotted-ish circle (fallback glyph)
        "open": "&#9675;",       # hollow circle
        "in-progress": "&#9679;",  # filled circle
        "done": "&#10003;",      # check
    }

    cols_html = []
    for s in statuses:
        items = by_status.get(s["value"], [])
        cards_html = []
        for t in items:
            pr = priorities.get(t["priority"], {"color": "#808080", "label": t["priority"]})
            due_label = relative_date_label(t["due"], today, completed=(s["value"] == "done"))
            sched_label = relative_date_label(t["scheduled"], today)
            date_parts = [d for d in (sched_label, due_label) if d]
            date_line = ('<span class="ltb-arrow">&#9656;</span>'.join(
                f'<span class="ltb-date">{esc(d)}</span>' for d in date_parts
            )) if date_parts else ""
            tag_html = "".join(f'<span class="ltb-tag">#{esc(tag)}</span>' for tag in t["tags"])
            cards_html.append(f'''
      <div class="ltb-card" style="border-left-color: {pr["color"]}">
        <div class="ltb-card-title">
          <span class="ltb-dot" style="background:{pr["color"]}"></span>{esc(t["title"])}
        </div>
        <div class="ltb-card-meta">{date_line}{tag_html}</div>
      </div>''')
        cols_html.append(f'''
    <div class="ltb-col">
      <div class="ltb-col-header" style="color:{s["color"]}">
        <span class="ltb-col-icon">{status_icon.get(s["value"], "&#9675;")}</span>
        {esc(s["label"])} <span class="ltb-col-count">({len(items)})</span>
      </div>
      <div class="ltb-col-body">{"".join(cards_html) if cards_html else '<div class="ltb-empty">No tasks</div>'}</div>
    </div>''')

    style = '''
<style>
.ltb-board { display: flex; gap: 0.9rem; overflow-x: auto; padding: 0.25rem 0 1rem 0; }
.ltb-col { flex: 0 0 260px; background: var(--lightgray); border-radius: 8px; padding: 0.6rem; }
.ltb-col-header { font-weight: 600; font-size: 0.95rem; margin-bottom: 0.5rem; display: flex; align-items: center; gap: 0.35rem; }
.ltb-col-count { color: var(--gray); font-weight: 400; font-size: 0.85rem; }
.ltb-col-icon { font-size: 0.8rem; }
.ltb-col-body { display: flex; flex-direction: column; gap: 0.5rem; }
.ltb-card { background: var(--light); border-left: 4px solid var(--gray); border-radius: 4px; padding: 0.5rem 0.6rem; box-shadow: 0 1px 2px rgba(0,0,0,0.08); }
.ltb-card-title { font-size: 0.88rem; font-weight: 500; display: flex; align-items: flex-start; gap: 0.35rem; }
.ltb-dot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-top: 0.4rem; flex: 0 0 auto; }
.ltb-card-meta { margin-top: 0.35rem; font-size: 0.78rem; color: var(--darkgray); display: flex; flex-wrap: wrap; gap: 0.3rem; align-items: center; }
.ltb-date { opacity: 0.85; }
.ltb-arrow { opacity: 0.5; font-size: 0.7rem; }
.ltb-tag { background: var(--highlight); border-radius: 3px; padding: 0.05rem 0.35rem; }
.ltb-empty { color: var(--gray); font-size: 0.82rem; font-style: italic; }
</style>
'''
    return style + '<div class="ltb-board">' + "".join(cols_html) + "</div>"


def splice_generated_section(original_text, generated_block):
    """Replace only the text between BEGIN_MARKER and END_MARKER in
    original_text with generated_block. Raises ValueError (never writes
    anything) if the markers are missing, duplicated, or out of order."""
    begin_count = original_text.count(BEGIN_MARKER)
    end_count = original_text.count(END_MARKER)

    if begin_count == 0 or end_count == 0:
        raise ValueError(
            f"{TARGET_PATH}: missing generated-section marker(s). "
            f"Found {begin_count} '{BEGIN_MARKER}' and {end_count} '{END_MARKER}'. "
            "Refusing to write — add both markers to the file by hand first."
        )
    if begin_count > 1 or end_count > 1:
        raise ValueError(
            f"{TARGET_PATH}: duplicate generated-section marker(s). "
            f"Found {begin_count} '{BEGIN_MARKER}' and {end_count} '{END_MARKER}'. "
            "Refusing to write — there must be exactly one of each."
        )

    begin_idx = original_text.index(BEGIN_MARKER)
    end_idx = original_text.index(END_MARKER)
    if end_idx < begin_idx:
        raise ValueError(
            f"{TARGET_PATH}: END marker appears before BEGIN marker. "
            "Refusing to write — check the marker order."
        )

    before = original_text[: begin_idx + len(BEGIN_MARKER)]
    after = original_text[end_idx:]
    return before + "\n" + generated_block + "\n" + after


def main():
    config = load_tasknotes_config(TASKNOTES_CONFIG)
    tasks = load_tasks(TASKS_DIR, config["task_tag"])
    today = date.today()
    board_html = render_board(tasks, config, today)
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    generated_block = (
        f"*Last generated {generated_at}, from `TaskNotes/Tasks/*.md` "
        f"({len(tasks)} tasks), grouped and colored per "
        "`.obsidian/plugins/tasknotes/data.json`. This block is rewritten on "
        "every push by `scripts/build_task_board.py` — do not hand-edit it; "
        "edit the task notes in Obsidian instead.*\n"
        f"{board_html}"
    )

    if not os.path.exists(TARGET_PATH):
        print(f"error: {TARGET_PATH} does not exist", file=sys.stderr)
        sys.exit(1)

    with open(TARGET_PATH, encoding="utf-8") as f:
        original_text = f.read()

    try:
        new_text = splice_generated_section(original_text, generated_block)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)

    with open(TARGET_PATH, "w", encoding="utf-8") as f:
        f.write(new_text)

    changed = " (unchanged)" if new_text == original_text else ""
    print(
        f"Updated generated section in {TARGET_PATH} "
        f"({len(tasks)} tasks across {len(config['statuses'])} columns){changed}"
    )


if __name__ == "__main__":
    main()