#!/usr/bin/env bash
# find-stale-wiki-links.sh
#
# Scans GitHub issues, PRs, and their comments for links to wiki pages
# that have been renamed or removed. Uses GraphQL search to find matches
# efficiently without pulling all data.
#
# Usage:
#   ./find-stale-wiki-links.sh                    # find and review each match
#   ./find-stale-wiki-links.sh --check            # report only, don't prompt
#   ./find-stale-wiki-links.sh --exhaustive       # also scan all labeled issues
#
# Configuration:
#   Set REPO and the REPLACEMENTS array below before running.
#   Requires: gh (GitHub CLI), jq

set -euo pipefail

REPO="brndnmtthws/conky"
REPO_OWNER="${REPO%%/*}"
REPO_NAME="${REPO##*/}"

# Map old wiki page paths to new ones.
# Format: "old-page-fragment|new-page-fragment"
REPLACEMENTS=(
    "Using-Lua-scripts-(Part-01)%3A-How-does-a-lua-script-work|Lua:-Evaluation"
    "Using-Lua-scripts-in-conky%3A-How-does-a-lua-script-work|Lua:-Evaluation"
    "How-to-Load-and-Use-Lua-Scripts|Lua:-Evaluation"
    "Drawing-from-Lua|Lua:-Drawing"
    "Using-Lua-scripts-(Part-03)%3A-Drawing-lines|Lua:-Drawing"
    "Using-Lua-scripts-(Part-04)%3A-Drawing-rectangles,-circles-and-arcs|Lua:-Drawing"
    "Using-Lua-scripts-(Part-05)%3A-Making-a-bar-meter-and-a-circle-meter|Lua:-Drawing"
    "Using-Lua-scripts-(Part-06)%3A-Borders-and-if-statements|Lua:-Drawing"
    "Using-Lua-scripts-(Part-07)%3A-Alarm-colors-and-complex-if-statements|Lua:-Drawing"
    "Using-Lua-scripts-(Part-08)%3A-Functions|Lua:-Lua-Basics"
    "Using-Lua-scripts-(Part-09)%3A-Function-parameters|Lua:-Lua-Basics"
    "Using-Lua-scripts-(Part-10)%3A-Table-parameters|Lua:-Lua-Basics"
    "Using-Lua-scripts-(Part-11)%3A-For-loops-and-cpu-chart|Lua:-Lua-Basics"
    "Using-Lua-scripts-(Part-12)%3A-Clock-and-circular-things|Lua:-Drawing"
    "Using-Lua-scripts-(Part-13)%3A-Useful-functions-and-code|Lua:-Lua-Basics"
    "Using-Lua-scripts-(Part-14)%3A-CLI-commands-timers-and-line-editing|Lua:-Shell-Integration"
    "Mouse-Events|Lua:-Mouse-Events"
    "Rendering-an-SVG-with-librsvg-and-Cairo|Lua:-Image-Rendering"
    "Lua|Lua:-Introduction"
)

# Search queries for GitHub's search API.
# GitHub indexes issue/PR bodies and comments together, so one query finds both.
# Each entry is a full search qualifier string appended to "repo:REPO".
# Use label filters to narrow broad terms that would otherwise match too many
# unrelated results.
SEARCH_QUERIES=(
    "Using-Lua-scripts"
    "How-to-Load-and-Use-Lua-Scripts"
    "Drawing-from-Lua"
    "Mouse-Events"
    "Rendering-an-SVG-with-librsvg-and-Cairo"
    "label:lua wiki"
)

# Labels to scan exhaustively with --exhaustive flag.
# Every issue/PR with these labels will have ALL comments checked, catching
# links that GitHub's search index might miss. This is much smaller than
# scanning the entire repo but covers the most likely places.
EXHAUSTIVE_LABELS=(
    "lua"
    "cairo"
    "svg"
    "mouse events"
    "documentation"
)

CHECK_ONLY=false
EXHAUSTIVE=false
for arg in "$@"; do
    case "$arg" in
        --check) CHECK_ONLY=true ;;
        --exhaustive) EXHAUSTIVE=true ;;
        -h|--help) echo "Usage: $0 [--check] [--exhaustive]"; exit 0 ;;
        *) echo "Unknown argument: $arg" >&2; exit 1 ;;
    esac
done

MATCHES_FILE=$(mktemp)
trap 'rm -f "$MATCHES_FILE"' EXIT

# Wiki URL prefix — replacements only apply after this prefix
WIKI_PREFIX="https://github.com/${REPO}/wiki/"

# Build sed replacement script from REPLACEMENTS array.
# Two passes per replacement:
#   1. Markdown links: ](old-url) → ](new-url)  (just swap the URL)
#   2. Bare autolinks: old-url → [old-url](new-url)  (wrap to preserve original text)
# Pass 1 runs first so those URLs are already replaced and won't match pass 2.
build_sed_script() {
    local pass1="" pass2=""
    local escaped_prefix
    escaped_prefix=$(printf '%s' "$WIKI_PREFIX" | sed 's|[/.]|\\&|g')
    for entry in "${REPLACEMENTS[@]}"; do
        local old="${entry%%|*}"
        local new="${entry##*|}"
        local old_url="${escaped_prefix}${old}"
        local new_url="${WIKI_PREFIX}${new}"
        # Pass 1: replace URL inside markdown link syntax ](url)
        pass1="${pass1}s|\\](${old_url})|](${new_url})|gi;"
        # Pass 2: remaining bare autolinks — wrap as [old-url](new-url)
        pass2="${pass2}s|${old_url}|[${WIKI_PREFIX}${old}](${new_url})|gi;"
    done
    echo "${pass1}${pass2}"
}

SED_SCRIPT=$(build_sed_script)

# Build a jq pattern for matching any old page name after the wiki prefix.
# jq uses PCRE-style regex, so we escape the URL prefix for regex.
build_jq_pattern() {
    local escaped_prefix
    escaped_prefix=$(printf '%s' "$WIKI_PREFIX" | sed 's|[./]|\\\0|g')
    local pages=""
    for entry in "${REPLACEMENTS[@]}"; do
        local old="${entry%%|*}"
        if [ -n "$pages" ]; then
            pages="${pages}|"
        fi
        pages="${pages}${old}"
    done
    echo "${escaped_prefix}(${pages})"
}

JQ_PATTERN=$(build_jq_pattern)

# Use GraphQL search to find issues/PRs mentioning old wiki pages.
# GitHub search indexes both bodies and comments, so a single search
# finds issues where either the body or any comment contains the term.
search_issues() {
    local search_query="$1"
    local cursor=""
    local has_next=true

    while [ "$has_next" = true ]; do
        local after_clause=""
        if [ -n "$cursor" ]; then
            after_clause=", after: \"${cursor}\""
        fi

        local query
        query=$(cat <<GRAPHQL
{
  search(query: "repo:${REPO} ${search_query}", type: ISSUE, first: 50${after_clause}) {
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on Issue {
        number
        url
        body
        comments(first: 100) {
          nodes { databaseId url body }
        }
      }
      ... on PullRequest {
        number
        url
        body
        comments(first: 100) {
          nodes { databaseId url body }
        }
      }
    }
  }
}
GRAPHQL
)

        local result
        result=$(gh api graphql -f query="$query" 2>/dev/null) || break

        # Extract issue/PR bodies that match
        echo "$result" | jq -r --arg pat "$JQ_PATTERN" '
            .data.search.nodes[]? |
            if (.body // "") | test($pat; "i") then
                "BODY\t\(.number)\t\(.url)"
            else empty end
        ' >> "$MATCHES_FILE" 2>/dev/null

        # Extract comments that match
        echo "$result" | jq -r --arg pat "$JQ_PATTERN" '
            .data.search.nodes[]? | .comments.nodes[]? |
            if (.body // "") | test($pat; "i") then
                "COMMENT\t\(.databaseId)\t\(.url)"
            else empty end
        ' >> "$MATCHES_FILE" 2>/dev/null

        has_next=$(echo "$result" | jq -r '.data.search.pageInfo.hasNextPage')
        cursor=$(echo "$result" | jq -r '.data.search.pageInfo.endCursor')

        sleep 0.3
    done
}

# Exhaustive search: paginate all issues/PRs with specific labels via GraphQL,
# checking every comment body. Slower but guaranteed to find everything within
# the labeled subset.
search_label_exhaustive() {
    local label="$1"
    local cursor=""
    local has_next=true

    while [ "$has_next" = true ]; do
        local after_clause=""
        if [ -n "$cursor" ]; then
            after_clause=", after: \"${cursor}\""
        fi

        local query
        query=$(cat <<GRAPHQL
{
  search(query: "repo:${REPO} label:${label}", type: ISSUE, first: 50${after_clause}) {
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
GRAPHQL
)

        local result
        result=$(gh api graphql -f query="$query" 2>/dev/null) || break

        # Check issue/PR bodies
        echo "$result" | jq -r --arg pat "$JQ_PATTERN" '
            .data.search.nodes[]? |
            if (.body // "") | test($pat; "i") then
                "BODY\t\(.number)\t\(.url)"
            else empty end
        ' >> "$MATCHES_FILE" 2>/dev/null

        # Check all comments
        echo "$result" | jq -r --arg pat "$JQ_PATTERN" '
            .data.search.nodes[]? | .comments.nodes[]? |
            if (.body // "") | test($pat; "i") then
                "COMMENT\t\(.databaseId)\t\(.url)"
            else empty end
        ' >> "$MATCHES_FILE" 2>/dev/null

        # Warn if any issue has >100 comments (would need further pagination)
        echo "$result" | jq -r '
            .data.search.nodes[]? |
            select(.comments.pageInfo.hasNextPage == true) |
            "  warning: \(.url) has >100 comments, some may be missed"
        ' 2>/dev/null

        has_next=$(echo "$result" | jq -r '.data.search.pageInfo.hasNextPage')
        cursor=$(echo "$result" | jq -r '.data.search.pageInfo.endCursor')

        sleep 0.3
    done
}

echo "Searching for stale wiki links in ${REPO}..."

# Phase 1: search-index based (fast, covers most cases)
for sq in "${SEARCH_QUERIES[@]}"; do
    echo "  searching: ${sq}"
    search_issues "$sq"
done

# Phase 2: exhaustive label scan (slower, catches what search index missed)
if [ "$EXHAUSTIVE" = true ]; then
    echo ""
    echo "Running exhaustive scan on labeled issues..."
    for label in "${EXHAUSTIVE_LABELS[@]}"; do
        echo "  scanning label: ${label}"
        search_label_exhaustive "$label"
    done
fi

# Deduplicate
sort -u "$MATCHES_FILE" -o "$MATCHES_FILE"
TOTAL=$(wc -l < "$MATCHES_FILE" | tr -d ' ')

if [ "$TOTAL" -eq 0 ]; then
    echo "No stale wiki links found."
    exit 0
fi

echo ""
echo "Found $TOTAL items with stale wiki links:"
echo ""
while IFS=$'\t' read -r type id url; do
    echo "  [$type] $url"
done < "$MATCHES_FILE"

if [ "$CHECK_ONLY" = true ]; then
    echo ""
    echo "Run without --check to review and update these individually."
    exit 0
fi

# Extract lines from body that contain old wiki links, showing before/after
show_diff() {
    local body="$1"
    local new_body="$2"

    # Show only the lines that changed
    local old_lines new_lines
    old_lines=$(diff <(printf '%s\n' "$body") <(printf '%s\n' "$new_body") \
        | grep '^< ' | sed 's/^< //' || true)
    new_lines=$(diff <(printf '%s\n' "$body") <(printf '%s\n' "$new_body") \
        | grep '^> ' | sed 's/^> //' || true)

    if [ -n "$old_lines" ]; then
        echo ""
        printf '  \033[31m- %s\033[0m\n' "$old_lines"
        printf '  \033[32m+ %s\033[0m\n' "$new_lines"
    fi
}

fetch_body() {
    local type="$1"
    local id="$2"

    if [ "$type" = "BODY" ]; then
        gh api "repos/${REPO}/issues/${id}" --jq '.body // ""'
    elif [ "$type" = "COMMENT" ]; then
        gh api "repos/${REPO}/issues/comments/${id}" --jq '.body // ""'
    fi
}

push_body() {
    local type="$1"
    local id="$2"
    local new_body="$3"

    if [ "$type" = "BODY" ]; then
        gh api "repos/${REPO}/issues/${id}" \
            --method PATCH -f body="$new_body" --silent
    elif [ "$type" = "COMMENT" ]; then
        gh api "repos/${REPO}/issues/comments/${id}" \
            --method PATCH -f body="$new_body" --silent
    fi
}

echo ""
echo "Reviewing each match individually..."
echo ""

updated=0
skipped=0

while IFS=$'\t' read -r type id url; do
    body=$(fetch_body "$type" "$id")
    new_body=$(printf '%s' "$body" | sed "$SED_SCRIPT")

    if [ "$body" = "$new_body" ]; then
        continue  # no actual changes after replacement
    fi

    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "[$type] $url"
    show_diff "$body" "$new_body"
    echo ""

    read -rp "  [y]es / [n]o / [o]pen in browser / [q]uit: " choice </dev/tty
        case "$choice" in
            o|O)
                # Open in browser, then ask again
                if command -v xdg-open &>/dev/null; then
                    xdg-open "$url" 2>/dev/null
                elif command -v open &>/dev/null; then
                    open "$url"
                else
                    echo "  Could not open browser. Visit: $url"
                fi
                read -rp "  Apply this change? [y/N/q] " choice2 </dev/tty
                case "$choice2" in
                    y|Y)
                        push_body "$type" "$id" "$new_body"
                        echo "  → Applied"
                        updated=$((updated + 1))
                        ;;
                    q|Q)
                        echo "  Quitting."
                        break
                        ;;
                    *)
                        echo "  → Skipped"
                        skipped=$((skipped + 1))
                        ;;
                esac
                ;;
            y|Y)
                push_body "$type" "$id" "$new_body"
                echo "  → Applied"
                updated=$((updated + 1))
                ;;
            q|Q)
                echo "  Quitting."
                break
                ;;
            *)
                echo "  → Skipped"
                skipped=$((skipped + 1))
                ;;
        esac

    sleep 0.3
done < "$MATCHES_FILE"

echo ""
echo "Done. Updated: $updated, Skipped: $skipped"
