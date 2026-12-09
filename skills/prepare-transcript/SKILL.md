---
name: prepare-transcript
description: Explicit-only. Writes a Claude Code session's whole conversation (every user and Claude message since the first, across compactions, with tool calls removed) to one text file, and gives a paste-ready first message for a fresh session to continue from it. An alternative to /compact that keeps every word.
disable-model-invocation: true
---

1. Run `python3 scripts/prepare_transcript.py` from this skill's directory. With no argument it uses the current session; if the user named another session, pass its ID or `.jsonl` path. If it reports that no session was given, ask the user for the session ID.
2. Tell the user the file path, message counts and size from its output. If it warns that early history wasn't found, say so plainly.
3. Give the first message it printed, unchanged, in a `text` code block for the user to paste into a fresh session.

Don't read the output file yourself: it would fill this session's context.
