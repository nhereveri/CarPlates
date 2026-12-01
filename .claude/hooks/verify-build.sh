#!/bin/bash
cd "$CLAUDE_PROJECT_DIR" || exit 0
state=.claude/.build-state
mkdir -p "$state"
hash=$(find CarPlates -name '*.swift' -print0 | sort -z | xargs -0 shasum 2>/dev/null | shasum | cut -d' ' -f1)
[ -n "$hash" ] || exit 0
[ "$(cat "$state/last-ok" 2>/dev/null)" = "$hash" ] && exit 0
log=$(mktemp)
if xcodebuild build -quiet -project CarPlates.xcodeproj -scheme CarPlates \
  -destination 'generic/platform=iOS Simulator' >"$log" 2>&1; then
  echo "$hash" >"$state/last-ok"
  echo 0 >"$state/fails"
  rm -f "$log"
  exit 0
fi
fails=$(( $(cat "$state/fails" 2>/dev/null || echo 0) + 1 ))
echo "$fails" >"$state/fails"
if [ "$fails" -gt 3 ]; then
  echo "Build still failing after 3 attempts; stopping the build check." >&2
  rm -f "$log"
  exit 0
fi
echo "Build failed. Fix these errors:" >&2
grep -E "error:" "$log" | sort -u | head -40 >&2
rm -f "$log"
exit 2
