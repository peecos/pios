#!/bin/sh
# PAL launcher sketch for Herdr panes — fictional teaching example, not an installer.
# Usage: pal-launch.example.sh <pal_id> <thread_id> <agent-cli> [cli args...]
#
# PAL_AUTHORITY is a placeholder command that answers binding/definition/receipt
# requests for your definition authority. Replace it with your environment's own
# supported interface. Nothing here grants access or chooses permissions.
set -eu
PAL_ID=$1; THREAD_ID=$2; CLI=$3; shift 3
: "${PAL_AUTHORITY:?set PAL_AUTHORITY to your authority client}"

# 1. The binding decides identity; labels, folders and hosts do not.
BINDING=$("$PAL_AUTHORITY" binding --pal "$PAL_ID" --thread "$THREAD_ID" --host "$(hostname)")

# 2. One exact revision, verified by hash.
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
"$PAL_AUTHORITY" definition --pal "$PAL_ID" --out "$WORK/PAL.md" --meta "$WORK/meta"
REVISION=$(sed -n 's/^revision=//p' "$WORK/meta")
EXPECTED=$(sed -n 's/^sha256=//p' "$WORK/meta")
ACTUAL=$(shasum -a 256 "$WORK/PAL.md" | cut -d' ' -f1)
[ "$ACTUAL" = "$EXPECTED" ] || { echo "definition hash mismatch; not starting as the Pal" >&2; exit 1; }

# 3. Opening identification and own-work instructions travel with the definition.
cat >> "$WORK/PAL.md" <<EOF

---
Session binding: $BINDING · revision $REVISION (${ACTUAL%"${ACTUAL#???????}"}).
Open with one line: <Pal name> › <thread name> · <host> · rev $REVISION (short hash),
then one line about this Pal's other active work from: $PAL_AUTHORITY own-work --pal $PAL_ID.
Write only within this thread's scope; coordinate other threads' items through them.
EOF

# 4. Identity, revision and hash in the session environment.
export PAL_ID PAL_REVISION="$REVISION" PAL_DEFINITION_SHA256="$ACTUAL" PAL_THREAD_ID="$THREAD_ID"

# 5. Receipt, then start the agent with its supported append-instructions option.
"$PAL_AUTHORITY" receipt --pal "$PAL_ID" --thread "$THREAD_ID" --revision "$REVISION" --sha256 "$ACTUAL"
case "$CLI" in
  claude) exec claude --append-system-prompt-file "$WORK/PAL.md" "$@" ;;
  *) echo "add your CLI's supported option for appending instructions from a file" >&2; exit 2 ;;
esac
