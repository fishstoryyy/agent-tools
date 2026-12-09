#!/usr/bin/env python3
"""Write a Claude Code session's full conversation to one text file.

Follows the session's main line back to its first message across compactions,
recovering history that forks dropped from other transcripts in the same
project folder. Keeps user and assistant messages and the questions shown to
the user; drops tool calls, tool output, reasoning and app notes.
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

CONFIG = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude"))
OUT_DIR = CONFIG / "conversation-text"
REMINDER = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
COMMAND = re.compile(r"<command-name>(.*?)</command-name>", re.S)
COMMAND_ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.S)


def load(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                rows.append(json.loads(line))
            except ValueError:
                pass
    return rows


def is_boundary(row):
    return row.get("type") == "system" and row.get("subtype") == "compact_boundary"


def is_message(row):
    return row.get("type") in ("user", "assistant") and not row.get("isSidechain")


class Transcript:
    def __init__(self, path):
        self.path = Path(path)
        self.rows = load(path)
        self.by_uuid = {r["uuid"]: r for r in self.rows if r.get("uuid")}

    def walk_back(self, uuid):
        """Rows from `uuid` back to the start of its segment, oldest first."""
        chain, seen = [], set()
        while uuid and uuid in self.by_uuid and uuid not in seen:
            seen.add(uuid)
            row = self.by_uuid[uuid]
            chain.append(row)
            uuid = row.get("parentUuid")
        chain.reverse()
        return chain

    def leaf(self):
        messages = [r for r in self.rows if is_message(r)]
        return messages[-1]["uuid"] if messages else None

    def title(self):
        titles = [r.get("customTitle") for r in self.rows if r.get("type") == "custom-title"]
        titles = [t for t in titles if t]
        return titles[-1] if titles else None


def find_session(session):
    session = session.removeprefix("local_")
    path = Path(session).expanduser()
    if path.suffix == ".jsonl" and path.exists():
        return path
    matches = sorted((CONFIG / "projects").glob(f"*/{session}.jsonl"))
    if not matches:
        sys.exit(f"No transcript found for session {session} under {CONFIG / 'projects'}")
    return matches[0]


def segments(target):
    """Walk the main line from the leaf, one compaction segment at a time.

    Yields (segment_rows, boundary_row) newest first; boundary_row is the
    compaction that starts the segment, or None for the first segment.
    """
    cache = {target.path: target}
    candidates = None
    current, uuid = target, target.leaf()
    while uuid:
        chain = current.walk_back(uuid)
        start = chain[0] if chain else None
        if not (start and is_boundary(start)):
            yield chain, None
            return
        yield chain[1:], start
        wanted = start.get("logicalParentUuid")
        found = None
        if candidates is None:
            candidates = [target.path] + sorted(
                (p for p in target.path.parent.glob("*.jsonl") if p != target.path),
                key=lambda p: p.stat().st_mtime,
                reverse=True,
            )
        for path in candidates:
            if path not in cache:
                if wanted.encode() not in path.read_bytes():
                    continue
                cache[path] = Transcript(path)
            t = cache[path]
            if wanted in t.by_uuid:
                # Reject copies whose history runs back into this same compaction.
                if not any(r.get("uuid") == start.get("uuid") for r in t.walk_back(wanted)):
                    found = t
                    break
        if not found:
            yield None, None
            return
        current, uuid = found, wanted


def text_of(row, answers):
    content = (row.get("message") or {}).get("content")
    if isinstance(content, str):
        content = [{"type": "text", "text": content}]
    parts = []
    for block in content or []:
        if not isinstance(block, dict):
            continue
        kind = block.get("type")
        if kind == "text":
            parts.append(block.get("text", ""))
        elif kind == "image":
            parts.append("[image]")
        elif kind == "tool_use":
            name, args = block.get("name", ""), block.get("input") or {}
            if name.endswith("wrap_up") and args.get("ask"):
                buttons = " / ".join(a.get("label") or a.get("action", "") for a in args.get("actions", []))
                parts.append(f"[Question shown to the user: {args['ask']}  Buttons: {buttons}]")
            elif name == "AskUserQuestion":
                questions = "; ".join(q.get("question", "") for q in args.get("questions", []))
                answer = answers.get(block.get("id"), "")
                parts.append(f"[Question shown to the user: {questions}]" + (f"\n[Answer: {answer}]" if answer else ""))
    text = REMINDER.sub("", "\n".join(parts)).strip()
    command = COMMAND.search(text)
    if command:
        args = COMMAND_ARGS.search(text)
        return f"{command.group(1).strip()} {args.group(1).strip() if args else ''}".strip()
    if text.startswith("<local-command"):
        return ""
    return text


def tool_answers(rows):
    answers = {}
    for row in rows:
        content = (row.get("message") or {}).get("content")
        if row.get("type") == "user" and isinstance(content, list):
            for block in content:
                if isinstance(block, dict) and block.get("type") == "tool_result":
                    value = block.get("content")
                    if isinstance(value, list):
                        value = " ".join(b.get("text", "") for b in value if isinstance(b, dict))
                    answers[block.get("tool_use_id")] = str(value or "").strip()
    return answers


def render(target):
    pieces, older = [], set()
    segs = list(segments(target))
    missing = segs and segs[-1][0] is None
    if missing:
        segs.pop()
    counts = {"user": 0, "assistant": 0}
    for i, (chain, boundary) in enumerate(reversed(segs)):
        if boundary is not None:
            when = boundary.get("timestamp", "")[:16].replace("T", " ")
            if i == 0:
                summary = next((r for r in chain if r.get("isCompactSummary")), None)
                pieces.append(
                    f"\n===== EARLIER HISTORY NOT FOUND (compaction {when} UTC); "
                    "the summary the session continued from follows =====\n"
                )
                if summary:
                    pieces.append(text_of(summary, {}) + "\n")
            pieces.append(f"\n===== COMPACTION ({when} UTC) =====\n")
        answers = tool_answers(chain)
        for row in chain:
            if not is_message(row) or row.get("isMeta") or row.get("isCompactSummary"):
                continue
            if row.get("uuid") in older:
                continue
            text = text_of(row, answers)
            if not text:
                continue
            older.add(row.get("uuid"))
            kind = row["type"]
            counts[kind] += 1
            stamp = row.get("timestamp", "")[:16].replace("T", " ")
            pieces.append(f"\n--- {'USER' if kind == 'user' else 'CLAUDE'} [{stamp} UTC] ---\n{text}\n")
        older.update(r.get("uuid") for r in chain)
    compactions = sum(1 for _, b in segs if b is not None)
    return "".join(pieces), counts, compactions, bool(missing)


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "session"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("session", nargs="?", default=os.environ.get("CLAUDE_CODE_SESSION_ID"),
                        help="session ID or .jsonl path (default: the current session)")
    parser.add_argument("--out", help="output file (default: ~/.claude/conversation-text/<title>-<date>-<id>.txt)")
    args = parser.parse_args()
    if not args.session:
        sys.exit("No session given and CLAUDE_CODE_SESSION_ID is not set; pass a session ID or .jsonl path.")

    target = Transcript(find_session(args.session))
    body, counts, compactions, missing = render(target)
    title = target.title() or target.path.stem
    session_id = target.path.stem
    out = Path(args.out) if args.out else OUT_DIR / f"{slug(title)}-{dt.date.today()}-{session_id[:8]}.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    header = (
        f"Conversation transcript: {title} (session {session_id})\n"
        "User and Claude messages from the first message to now, across compactions. "
        "Tool calls, tool output and app notes are removed.\n"
    )
    out.write_text(header + body, encoding="utf-8")

    chars = len(header) + len(body)
    print(f"file: {out}")
    print(f"messages: {counts['user']} user, {counts['assistant']} Claude; compactions crossed: {compactions}")
    print(f"size: {chars:,} characters (~{chars // 4:,} tokens)")
    if missing:
        print("warning: history before the earliest compaction was not found in any transcript; "
              "the file includes that compaction's summary instead")
    print()
    print("first message for the fresh session:")
    print(
        f"We're continuing a conversation from another session. Read {out} in full, to the end, before doing "
        "anything else. It is our whole conversation with tool calls removed. The conversation records what "
        "we discussed and decided; the files (code, docs, notes) hold what was actually built and written down. "
        "When the work touches a file, read it rather than working from the conversation's account of it. "
        "When you're done, tell me in a few lines where things stand and what's open, then wait for me."
    )


if __name__ == "__main__":
    main()
