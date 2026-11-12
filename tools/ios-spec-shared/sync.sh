#!/bin/bash
# sync.sh — copy the master spec-conventions.md, glossary.md, profiles/ and trace.py into every mobile-* spec skill.
# Edit the files next to this script, never the copies inside the skills.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
skills="$here/../../src/ios_spec_driven_installer/templates/content/skills"
for s in mobile-prd mobile-design-direction mobile-screens mobile-wireframe mobile-flow mobile-logic mobile-roadmap mobile-trace; do
  mkdir -p "$skills/$s/references/profiles" "$skills/$s/scripts"
  cp "$here/spec-conventions.md" "$skills/$s/references/spec-conventions.md"
  cp "$here/glossary.md" "$skills/$s/references/glossary.md"
  cp "$here/profiles/"*.md "$skills/$s/references/profiles/"
  cp "$here/trace.py" "$skills/$s/scripts/trace.py"
  chmod +x "$skills/$s/scripts/trace.py"
  echo "synced $s"
done
