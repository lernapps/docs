#!/usr/bin/env python3
"""Convert a Claude Code transcript (JSONL) to the import format of the office.

Rule (the same as for the sessions fetched from the remote interface):
- keep the messages of the human: user entries with string content and origin kind "human";
- for each of them, keep the last text of the assistant before it (the text after the last human message
  only with --final: while the turn goes on it still changes, and an import must keep earlier lines);
- drop tool calls, tool results, thinking, hooks, task notifications and messages of other sessions.
Secrets are masked. The environment variable OFFICE_SYNC_REPO names the repository of the session; it goes
into the source. Usage: cc2office.py <transcript.jsonl> [--final] > conversation.json
"""
import json, os, re, sys

SECRET = re.compile(
    r"(-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----"
    r"|\bsk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    r"|\b(?:opl|ost)_[A-Za-z0-9_-]{16,}|[?&](?:token|code)=[A-Za-z0-9_-]{12,}"
    r"|(?i:(?:token|secret|password|api[_-]?key)\s*[=:]\s*)\S+)", re.S)


REPO = os.environ.get("OFFICE_SYNC_REPO", "")


def clean(text):
    return SECRET.sub("[redacted]", text).strip()


def main(path, final=False):
    utts, title, session, last = [], None, None, None
    for line in open(path, encoding="utf-8"):
        d = json.loads(line)
        t = d.get("type")
        if t == "ai-title":
            title = d.get("aiTitle") or title
        if t not in ("user", "assistant") or d.get("isSidechain"):
            continue
        session = session or d.get("sessionId")
        content = d["message"]["content"]
        if t == "assistant":
            text = clean("\n".join(b["text"] for b in content if b.get("type") == "text"))
            if text:
                last = {"speaker": "claude", "text": text, "time": d.get("timestamp")}
            continue
        origin = d.get("origin")
        if not (isinstance(content, str) and isinstance(origin, dict) and origin.get("kind") == "human"):
            continue
        text = clean(content)
        if not text or text.startswith("<"):
            continue
        if last:
            utts.append(last)
            last = None
        utts.append({"speaker": "oliver", "text": text, "time": d.get("timestamp")})
    if last and final:
        utts.append(last)
    json.dump({
        "source": "Claude Code session " + (session or path) + (" in " + REPO if REPO else ""),
        "title": title or "Coding session",
        "participants": [{"id": "oliver", "name": "Oliver", "kind": "human"},
                         {"id": "claude", "name": "Claude", "kind": "agent"}],
        "utterances": utts}, sys.stdout, ensure_ascii=False)


main([a for a in sys.argv[1:] if not a.startswith('--')][0], '--final' in sys.argv)
