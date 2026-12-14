#!/usr/bin/env python3
"""SessionStart hook: offer the claude-md-interview when a project's CLAUDE.md
is missing or effectively empty.

Silent (prints nothing) when the project already has a CLAUDE.md with real
content, when the folder is the home directory or the filesystem root, or when
the project has opted out with a `.claude/skip-claude-md-interview` file.
"""
import json
import os
import re
import sys

MIN_MEANINGFUL_LINES = 3  # fewer than this many real lines counts as "empty"

PLACEHOLDER = re.compile(r"^(todo|tbd|tba|wip|coming soon|placeholder|\.\.\.|-)\W*$", re.I)


def meaningful_lines(text: str) -> int:
    """Count lines that carry an instruction or fact, ignoring headings,
    blank lines, HTML comments and placeholder text."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    count = 0
    for raw in text.splitlines():
        line = raw.strip().lstrip("-*>").strip()
        if not line or raw.lstrip().startswith("#"):
            continue
        if PLACEHOLDER.match(line):
            continue
        count += 1
    return count


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        payload = {}

    project = os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or os.getcwd()
    project = os.path.realpath(project)
    home = os.path.realpath(os.path.expanduser("~"))

    if project in (home, "/") or os.path.exists(
        os.path.join(project, ".claude", "skip-claude-md-interview")
    ):
        return

    candidates = [os.path.join(project, "CLAUDE.md"), os.path.join(project, ".claude", "CLAUDE.md")]
    existing = [p for p in candidates if os.path.isfile(p)]

    best = 0
    for path in existing:
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                best = max(best, meaningful_lines(fh.read()))
        except OSError:
            pass

    if best >= MIN_MEANINGFUL_LINES:
        return  # a real CLAUDE.md is already there

    if existing:
        state = (
            f"{os.path.relpath(existing[0], project)} exists but is effectively empty "
            f"({best} meaningful line(s))"
        )
    else:
        state = "this project has no CLAUDE.md (checked ./CLAUDE.md and ./.claude/CLAUDE.md)"

    context = f"""CLAUDE.md CHECK (from the user's SessionStart hook): {state}.

At the start of your first reply in this session, before anything else, tell the user this in one sentence and offer to run the `claude-md-interview` skill to build it. Ask once. If they say no or ignore it, drop it and do their request.

If they say yes, load the `claude-md-interview` skill (listed as `project-interview:claude-md-interview` when installed as a plugin) and follow it fully, with these extra requirements from the user, who wants the file to be exactly what they want and never vague:
- Ask one question at a time. Read the folder first and never ask what the files already answer.
- When an answer is vague ("keep it clean", "be professional", "make it good"), ask one follow-up for a concrete example or a checkable rule before moving on.
- Every line in the draft must come from something the user said or something you verified in the folder. No generic advice, no guesses, no filler. Mark unknowns as `TBD: <question>` instead of inventing.
- Every rule must be specific enough to check (a file, a command, a number, a named thing), in the user's own words.
- Show the complete draft in chat and get the user's explicit approval before writing the file. Apply their edits and show the changed lines again if they asked for changes.
- If a CLAUDE.md exists (even nearly empty), show what will change before overwriting it.

The user can turn this check off for one project by creating `.claude/skip-claude-md-interview`."""

    print(
        json.dumps(
            {
                "systemMessage": f"CLAUDE.md check: {state}. Claude will offer a short interview to write it.",
                "hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": context},
            }
        )
    )


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass  # never block a session start
