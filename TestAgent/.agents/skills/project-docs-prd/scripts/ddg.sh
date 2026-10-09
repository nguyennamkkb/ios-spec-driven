#!/bin/bash
# ddg.sh — DuckDuckGo lite search fallback for PRD market research.
# Use when the harness has no WebSearch tool: bash scripts/ddg.sh "query".
# Prints one "URL | title" per line.
q="$1"
[ -z "$q" ] && { echo "usage: ddg.sh \"query\"" >&2; exit 1; }
curl -sL -A "Mozilla/5.0" --data-urlencode "q=$q" "https://lite.duckduckgo.com/lite/" \
  | grep -o '<a rel="nofollow" href="[^"]*"[^>]*>[^<]*</a>' \
  | sed -e 's/^<a rel="nofollow" href="//' -e 's/"[^>]*>/ | /' -e 's|</a>$||' \
        -e 's/&amp;/\&/g' -e "s/&#x27;/'/g" -e 's/&quot;/"/g' -e 's/&gt;/>/g' -e 's/&lt;/</g'
