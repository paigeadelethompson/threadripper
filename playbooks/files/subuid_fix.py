#!/usr/bin/env python3
"""Give the `dockremap` user a non-overlapping subordinate UID/GID range.

Docker's `--userns-remap=default` picks the first free range starting at 100000
and can collide with existing user ranges (e.g. sq:100000:65536). This script
checks both /etc/subuid and /etc/subgid, allocates the first 65536-wide range
at/after 100000 that overlaps no other entry in either file, and keeps the
dockremap UID and GID ranges identical. Idempotent; prints JSON on stdout.
"""
import json
import sys

SUBUID = "/etc/subuid"
SUBGID = "/etc/subgid"
SIZE = int(sys.argv[1]) if len(sys.argv) > 1 else 65536
START_MIN = 100000
USER = "dockremap"


def read(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read().splitlines()
    except FileNotFoundError:
        return []


def parse(lines):
    entries = []
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        parts = stripped.split(":")
        if len(parts) == 3 and parts[1].isdigit() and parts[2].isdigit():
            entries.append((parts[0], int(parts[1]), int(parts[2])))
    return entries


def overlaps(a_start, a_count, b_start, b_count):
    return a_start < b_start + b_count and b_start < a_start + a_count


def other_entries(lines):
    return [e for e in parse(lines) if e[0] != USER]


def find_free(occupied):
    start = START_MIN
    while True:
        if not any(overlaps(start, SIZE, s, c) for s, c in occupied):
            return start
        start += SIZE


subuid_lines = read(SUBUID)
subgid_lines = read(SUBGID)
uid_others = other_entries(subuid_lines)
gid_others = other_entries(subgid_lines)
uid_dock = [e for e in parse(subuid_lines) if e[0] == USER]
gid_dock = [e for e in parse(subgid_lines) if e[0] == USER]

occupied = [(s, c) for _, s, c in uid_others + gid_others]

needs_fix = len(uid_dock) != 1 or len(gid_dock) != 1
if not needs_fix:
    ds, dc = uid_dock[0][1], uid_dock[0][2]
    gs, gc = gid_dock[0][1], gid_dock[0][2]
    if ds != gs or dc != SIZE or gc != SIZE:
        needs_fix = True
    if any(overlaps(ds, dc, s, c) for s, c in uid_others):
        needs_fix = True
    if any(overlaps(gs, gc, s, c) for s, c in gid_others):
        needs_fix = True

if not needs_fix:
    print(json.dumps({"changed": False, "dockremap_start": uid_dock[0][1], "size": SIZE}))
    sys.exit(0)

start = find_free(occupied)


def write_lines(path, lines, new_start):
    kept = []
    for line in lines:
        stripped = line.strip()
        is_dockremap = bool(
            stripped
            and not stripped.startswith("#")
            and stripped.split(":")[0] == USER
        )
        if not is_dockremap:
            kept.append(line)
    kept.append(f"{USER}:{new_start}:{SIZE}")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(kept).rstrip("\n") + "\n")


write_lines(SUBUID, subuid_lines, start)
write_lines(SUBGID, subgid_lines, start)
print(json.dumps({"changed": True, "dockremap_start": start, "size": SIZE}))
