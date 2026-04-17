#!/usr/bin/env python3
"""
find-stale-wiki-links.py

Scans GitHub issues, PRs, and their comments for links to wiki pages
that have been renamed or removed. Uses GraphQL search to find matches
efficiently without pulling all data.

Usage:
    ./find-stale-wiki-links.py                  # find and review each match
    ./find-stale-wiki-links.py --check          # report only, don't prompt
    ./find-stale-wiki-links.py --exhaustive     # also scan all labeled issues

Requires: gh (GitHub CLI)
"""

import argparse
import json
import re
import subprocess
import sys
import time
import webbrowser
from dataclasses import dataclass

REPO = "brndnmtthws/conky"
WIKI_PREFIX = f"https://github.com/{REPO}/wiki/"

# Old page name → new page name (without wiki prefix)
REPLACEMENTS = {
    "Using-Lua-scripts-(Part-01)%3A-How-does-a-lua-script-work": "Lua:-Evaluation",
    "Using-Lua-scripts-in-conky%3A-How-does-a-lua-script-work": "Lua:-Evaluation",
    "How-to-Load-and-Use-Lua-Scripts": "Lua:-Evaluation",
    "Drawing-from-Lua": "Lua:-Drawing",
    "Using-Lua-scripts-(Part-03)%3A-Drawing-lines": "Lua:-Drawing",
    "Using-Lua-scripts-(Part-04)%3A-Drawing-rectangles,-circles-and-arcs": "Lua:-Drawing",
    "Using-Lua-scripts-(Part-05)%3A-Making-a-bar-meter-and-a-circle-meter": "Lua:-Drawing",
    "Using-Lua-scripts-(Part-06)%3A-Borders-and-if-statements": "Lua:-Drawing",
    "Using-Lua-scripts-(Part-07)%3A-Alarm-colors-and-complex-if-statements": "Lua:-Drawing",
    "Using-Lua-scripts-(Part-08)%3A-Functions": "Lua:-Lua-Basics",
    "Using-Lua-scripts-(Part-09)%3A-Function-parameters": "Lua:-Lua-Basics",
    "Using-Lua-scripts-(Part-10)%3A-Table-parameters": "Lua:-Lua-Basics",
    "Using-Lua-scripts-(Part-11)%3A-For-loops-and-cpu-chart": "Lua:-Lua-Basics",
    "Using-Lua-scripts-(Part-12)%3A-Clock-and-circular-things": "Lua:-Drawing",
    "Using-Lua-scripts-(Part-13)%3A-Useful-functions-and-code": "Lua:-Lua-Basics",
    "Using-Lua-scripts-(Part-14)%3A-CLI-commands-timers-and-line-editing": "Lua:-Shell-Integration",
    "Mouse-Events": "Lua:-Mouse-Events",
    "Rendering-an-SVG-with-librsvg-and-Cairo": "Lua:-Image-Rendering",
    # "Lua" is handled specially to avoid matching "Lua:-*" pages
}

# Search queries for GitHub's search API.
SEARCH_QUERIES = [
    "Using-Lua-scripts",
    "How-to-Load-and-Use-Lua-Scripts",
    "Drawing-from-Lua",
    "Mouse-Events",
    "Rendering-an-SVG-with-librsvg-and-Cairo",
    "label:lua wiki",
]

# Labels marking issues that should be included in --exhaustive comment search.
EXHAUSTIVE_LABELS = [
    "lua",
    "cairo",
    "svg",
    "mouse events",
    "documentation",
    "wiki",
]


@dataclass
class Match:
    kind: str  # "BODY" or "COMMENT"
    id: str  # issue number or comment database ID
    url: str  # html URL


def gh_graphql(query: str) -> dict:
    """Run a GraphQL query via gh CLI."""
    result = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={query}"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"  GraphQL error: {result.stderr.strip()}", file=sys.stderr)
        return {}
    return json.loads(result.stdout)


def gh_rest(endpoint: str, method: str = "GET", **fields) -> dict | str:
    """Call a REST endpoint via gh CLI."""
    cmd = ["gh", "api", endpoint]
    if method != "GET":
        cmd += ["--method", method]
    for key, value in fields.items():
        cmd += ["-f", f"{key}={value}"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  REST error: {result.stderr.strip()}", file=sys.stderr)
        return {}
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return result.stdout


# ---------------------------------------------------------------------------
# Replacement logic
# ---------------------------------------------------------------------------


def _build_pattern() -> re.Pattern:
    """Build a regex that matches any old wiki URL.

    Handles:
    - Markdown links: [text](wiki/Old-Page) → [text](wiki/New-Page)
    - Bare autolinks: wiki/Old-Page → [wiki/Old-Page](wiki/New-Page)
    - The special "Lua" page (must not match "Lua:-*")
    """
    prefix = re.escape(WIKI_PREFIX)
    # Sort by length descending so longer matches are tried first
    pages = sorted(REPLACEMENTS.keys(), key=len, reverse=True)
    page_alts = "|".join(re.escape(p) for p in pages)
    # Add the special Lua page — only match when NOT followed by any character
    # that could be part of a wiki page name (letters, digits, hyphens, colons, %, _)
    lua_alt = r"Lua(?![\w:%-])"
    full_pattern = rf"({prefix})({page_alts}|{lua_alt})"
    return re.compile(full_pattern, re.IGNORECASE)


WIKI_PATTERN = _build_pattern()

# Regex to detect if a match is inside a markdown link's URL portion: ](url)
# We check for ]( immediately before the wiki URL
MARKDOWN_LINK_URL = re.compile(
    r"\]\(" + re.escape(WIKI_PREFIX),
    re.IGNORECASE,
)

# Regex to detect if a match is inside a markdown link's display text: [url](
# We check for [ before the wiki URL (it's the display text of an existing link)
MARKDOWN_LINK_TEXT = re.compile(
    r"\[" + re.escape(WIKI_PREFIX),
    re.IGNORECASE,
)


# Patterns for markdown code regions that should not be modified
_FENCED_CODE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
_INLINE_CODE = re.compile(r"`[^`\n]+`")


def _find_code_regions(text: str) -> list[tuple[int, int]]:
    """Return a sorted list of (start, end) ranges for code blocks and spans."""
    regions = []
    for m in _FENCED_CODE.finditer(text):
        regions.append((m.start(), m.end()))
    for m in _INLINE_CODE.finditer(text):
        regions.append((m.start(), m.end()))
    regions.sort()
    return regions


def _in_code_region(pos: int, regions: list[tuple[int, int]]) -> bool:
    """Check if a position falls inside any code region."""
    for start, end in regions:
        if start > pos:
            return False  # regions are sorted, no need to check further
        if start <= pos < end:
            return True
    return False


def apply_replacements(body: str) -> str:
    """Apply all wiki link replacements to a body string."""
    code_regions = _find_code_regions(body)

    def replacer(m: re.Match) -> str:
        # Skip matches inside code blocks or inline code
        if _in_code_region(m.start(), code_regions):
            return m.group(0)

        prefix = m.group(1)  # the wiki URL prefix
        old_page = m.group(2)  # the old page name

        # Look up new page name
        if old_page.lower() == "lua":
            new_page = "Lua:-Introduction"
        else:
            # Find case-insensitive match in REPLACEMENTS
            new_page = None
            for old_key, new_val in REPLACEMENTS.items():
                if old_key.lower() == old_page.lower():
                    new_page = new_val
                    break
            if new_page is None:
                return m.group(0)  # no match, leave unchanged

        old_url = f"{WIKI_PREFIX}{old_page}"
        new_url = f"{WIKI_PREFIX}{new_page}"

        # Check what's before this match in the original string
        before = body[: m.start()]

        # If this URL is inside a markdown link's URL portion: ](url)
        # → just replace the URL
        if before.endswith("]("):
            return new_url

        # If this URL is inside a markdown link's display text: [url](...)
        # → leave it alone (it's already been wrapped as display text)
        if before.endswith("["):
            return m.group(0)

        # Otherwise it's a bare autolink → wrap as [old-url](new-url)
        return f"[{old_url}]({new_url})"

    return WIKI_PATTERN.sub(replacer, body)


# ---------------------------------------------------------------------------
# Search
# ---------------------------------------------------------------------------


def extract_matches(data: dict, pattern: re.Pattern) -> list[Match]:
    """Extract matches from a GraphQL search result."""
    matches = []
    nodes = data.get("data", {}).get("search", {}).get("nodes", [])
    for node in nodes:
        if not node:
            continue
        body = node.get("body") or ""
        if pattern.search(body):
            matches.append(Match("BODY", str(node["number"]), node["url"]))
        for comment in (node.get("comments") or {}).get("nodes", []):
            if not comment:
                continue
            cbody = comment.get("body") or ""
            if pattern.search(cbody):
                matches.append(
                    Match("COMMENT", str(comment["databaseId"]), comment["url"])
                )
        # Warn about truncated comments
        comments_page = (node.get("comments") or {}).get("pageInfo", {})
        if comments_page.get("hasNextPage"):
            print(f"  warning: {node['url']} has >100 comments, some may be missed")
    return matches


GRAPHQL_SEARCH = """
query($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 50, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on Issue {
        number
        url
        body
        comments(first: 100) {
          nodes { databaseId url body }
          pageInfo { hasNextPage }
        }
      }
      ... on PullRequest {
        number
        url
        body
        comments(first: 100) {
          nodes { databaseId url body }
          pageInfo { hasNextPage }
        }
      }
    }
  }
}
"""


def search_paginated(query: str, pattern: re.Pattern) -> list[Match]:
    """Run a paginated GraphQL search and return all matches."""
    search_q = f"repo:{REPO} {query}"
    matches = []
    cursor = None
    while True:
        cmd = [
            "gh",
            "api",
            "graphql",
            "-f",
            f"query={GRAPHQL_SEARCH}",
            "-f",
            f"q={search_q}",
        ]
        if cursor:
            cmd += ["-f", f"after={cursor}"]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"  GraphQL error: {result.stderr.strip()}", file=sys.stderr)
            break
        data = json.loads(result.stdout)
        matches.extend(extract_matches(data, pattern))
        page_info = data.get("data", {}).get("search", {}).get("pageInfo", {})
        if not page_info.get("hasNextPage"):
            break
        cursor = page_info["endCursor"]
        time.sleep(0.3)
    return matches


# ---------------------------------------------------------------------------
# Display
# ---------------------------------------------------------------------------

RED = "\033[31m"
GREEN = "\033[32m"
RESET = "\033[0m"
BOLD = "\033[1m"
SEPARATOR = "━" * 40


def show_diff(old: str, new: str):
    """Show only the lines that changed, in color."""
    old_lines = old.splitlines()
    new_lines = new.splitlines()
    # Simple line-by-line diff
    import difflib

    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(
        None, old_lines, new_lines
    ).get_opcodes():
        if tag == "equal":
            continue
        if tag in ("replace", "delete"):
            for line in old_lines[i1:i2]:
                print(f"  {RED}- {line}{RESET}")
        if tag in ("replace", "insert"):
            for line in new_lines[j1:j2]:
                print(f"  {GREEN}+ {line}{RESET}")


def prompt_choice(url: str) -> str:
    """Prompt for y/n/o/q, reading from /dev/tty to work in piped contexts."""
    try:
        tty = open("/dev/tty", "r")
    except OSError:
        tty = sys.stdin

    try:
        while True:
            print("  [y]es / [n]o / [o]pen in browser / [q]uit: ", end="", flush=True)
            choice = tty.readline().strip().lower()
            if choice in ("y", "n", "q"):
                return choice
            if choice == "o":
                try:
                    webbrowser.open(url)
                except Exception:
                    print(f"  Could not open browser. Visit: {url}")
                print("  Apply this change? [y/n/q]: ", end="", flush=True)
                choice2 = tty.readline().strip().lower()
                if choice2 in ("y", "n", "q"):
                    return choice2
                return "n"
            if choice == "":
                return "n"
    finally:
        if tty is not sys.stdin:
            tty.close()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main():
    parser = argparse.ArgumentParser(
        description="Find and fix stale wiki links in GitHub issues/PRs.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Report only, don't prompt for edits",
    )
    parser.add_argument(
        "--exhaustive",
        action="store_true",
        help="Also scan all labeled issues (downloads more data)",
    )
    args = parser.parse_args()

    pattern = WIKI_PATTERN

    # Phase 1: search-index based
    all_matches: list[Match] = []
    print(f"Searching for stale wiki links in {REPO}...")
    for query in SEARCH_QUERIES:
        print(f"  searching: {query}")
        all_matches.extend(search_paginated(query, pattern))

    # Phase 2: exhaustive label scan
    if args.exhaustive:
        print()
        print("Running exhaustive scan on labeled issues...")
        for label in EXHAUSTIVE_LABELS:
            print(f'  scanning label: "{label}"')
            all_matches.extend(search_paginated(f'label:"{label}"', pattern))

    # Deduplicate by (kind, id)
    seen = set()
    unique_candidates = []
    for m in all_matches:
        key = (m.kind, m.id)
        if key not in seen:
            seen.add(key)
            unique_candidates.append(m)

    if not unique_candidates:
        print("No stale wiki links found.")
        return

    # Verify each candidate produces an actual change
    print(f"\nChecking {len(unique_candidates)} candidates...")
    actionable: list[tuple[Match, str, str]] = []  # (match, old_body, new_body)
    for m in unique_candidates:
        if m.kind == "BODY":
            data = gh_rest(f"repos/{REPO}/issues/{m.id}")
            body = data.get("body", "") if isinstance(data, dict) else ""
        else:
            data = gh_rest(f"repos/{REPO}/issues/comments/{m.id}")
            body = data.get("body", "") if isinstance(data, dict) else ""

        new_body = apply_replacements(body)
        if body != new_body:
            actionable.append((m, body, new_body))
        time.sleep(0.1)

    if not actionable:
        print("No actionable stale wiki links found.")
        return

    print(f"Found {len(actionable)} items with stale wiki links:\n")
    for m, _, _ in actionable:
        print(f"  [{m.kind}] {m.url}")

    if args.check:
        print("\nRun without --check to review and update these individually.")
        return

    # Interactive review
    print()
    updated = 0
    skipped = 0

    for m, body, new_body in actionable:
        print(SEPARATOR)
        print(f"[{m.kind}] {m.url}")
        show_diff(body, new_body)
        print()

        choice = prompt_choice(m.url)

        if choice == "y":
            if m.kind == "BODY":
                gh_rest(f"repos/{REPO}/issues/{m.id}", method="PATCH", body=new_body)
            else:
                gh_rest(
                    f"repos/{REPO}/issues/comments/{m.id}",
                    method="PATCH",
                    body=new_body,
                )
            print("  → Applied")
            updated += 1
        elif choice == "q":
            print("  Quitting.")
            break
        else:
            print("  → Skipped")
            skipped += 1

        time.sleep(0.3)

    if updated or skipped:
        print(f"\nDone. Updated: {updated}, Skipped: {skipped}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted.")
        sys.exit(1)
