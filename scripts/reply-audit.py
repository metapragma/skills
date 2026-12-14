#!/usr/bin/env python3
"""Measure the length of Claude Code replies, by version of the global CLAUDE.md.

Reads the session transcripts in ~/.claude/projects and prints, for each
version of the reply rules, the median and p90 word count of the final reply
of each turn, and the share of replies above 300 words.
"""

from __future__ import annotations

import argparse
import json
import time
from collections import defaultdict
from pathlib import Path

PROJECTS = Path.home() / ".claude" / "projects"
GLOBAL_FILE = ".claude/CLAUDE.md"
LONG_REPLY = 300

# Newest first: the first marker found in CLAUDE.md names the version.
VERSIONS = [
    ("word limit", "Chat reply limit"),
    ("brevity line", "Brevity and STE override"),
    ("STE line", "80-100% of the way to ASD-STE100"),
]


def version_of(content: str) -> str:
    for name, marker in VERSIONS:
        if marker in content:
            return name
    return "import only"


def final_replies(transcript: Path):
    """Yield (version, word count) for the last text block of each turn."""
    version = None
    texts: list[str] = []
    with transcript.open() as lines:
        for line in lines:
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            if record.get("isSidechain"):
                continue

            if record.get("type") == "attachment":
                attachment = record.get("attachment") or {}
                if attachment.get("type") == "instructions":
                    files = attachment.get("files", [])
                    # The global file imports ~/.codex/AGENTS.md, so the rules
                    # can be in either file of the same attachment.
                    if any(file["path"].endswith(GLOBAL_FILE) for file in files):
                        version = version_of("\n".join(file["content"] for file in files))

            elif record.get("type") == "assistant":
                message = record.get("message", {})
                texts += [
                    block["text"]
                    for block in message.get("content") or []
                    if block.get("type") == "text"
                ]
                if message.get("stop_reason") == "end_turn":
                    if texts and version:
                        yield version, len(texts[-1].split())
                    texts = []


def summary(counts: list[int]) -> str:
    counts = sorted(counts)
    n = len(counts)
    long_share = 100 * sum(c > LONG_REPLY for c in counts) // n
    return (
        f"n={n:5d}  median={counts[n // 2]:4d}  "
        f"p90={counts[int(n * 0.9)]:4d}  >{LONG_REPLY}w={long_share}%"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--days", type=int, help="only sessions changed in the last N days")
    args = parser.parse_args()

    cutoff = time.time() - args.days * 86400 if args.days else 0
    by_version: dict[str, list[int]] = defaultdict(list)
    for transcript in PROJECTS.glob("*/*.jsonl"):
        if transcript.stat().st_mtime < cutoff:
            continue
        for version, words in final_replies(transcript):
            by_version[version].append(words)

    for name in ["import only", *(name for name, _ in reversed(VERSIONS))]:
        if by_version[name]:
            print(f"{name:13s} {summary(by_version[name])}")


if __name__ == "__main__":
    main()
