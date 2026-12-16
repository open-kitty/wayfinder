#!/usr/bin/env bash
# Apply .github/labels.yml to a GitHub repository.
#
#   scripts/apply-labels.sh                         # dry run: list the manifest (does not read the live labels)
#   scripts/apply-labels.sh --apply                 # create or update the labels
#   scripts/apply-labels.sh --apply --prune         # also delete unused retired labels
#   scripts/apply-labels.sh --apply --repo o/r      # target another repository
#
# Idempotent. A missing label is created; an existing one gets the manifest's
# colour and description (gh label create --force). No label is renamed. A label
# listed under `retire:` is deleted only with --prune, only if it still exists,
# and only if no issue or pull request carries it; otherwise it is reported and
# kept. Needs the GitHub CLI (gh), authenticated with rights to manage labels.
set -euo pipefail

repo="open-kitty/wayfinder"
apply=false
prune=false
manifest="$(cd "$(dirname "$0")/.." && pwd)/.github/labels.yml"

while [ $# -gt 0 ]; do
  case "$1" in
    --apply) apply=true ;;
    --prune) prune=true ;;
    --repo) repo="$2"; shift ;;
    --manifest) manifest="$2"; shift ;;
    -h|--help) sed -n '2,13p' "$0"; exit 0 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
  shift
done

[ -f "$manifest" ] || { echo "manifest not found: $manifest" >&2; exit 2; }

unquote() { local s="${1#*:}"; s="${s#"${s%%[![:space:]]*}"}"; s="${s#\"}"; printf '%s' "${s%\"}"; }

# Labels: name/color/description triples in the manifest's fixed format.
entries="$(awk '
  function val(s) { sub(/^[^:]*:[ ]*"/, "", s); sub(/"[ ]*$/, "", s); return s }
  /^- name:/        { name = val($0) }
  /^  color:/       { color = val($0) }
  /^  description:/ { print name "\t" color "\t" val($0) }
' "$manifest")"
retired="$(grep -E '^- retire:' "$manifest" || true)"

count=0
while IFS=$'\t' read -r name color description; do
  [ -n "$name" ] || continue
  count=$((count + 1))
  if $apply; then
    gh label create "$name" --repo "$repo" --color "$color" --description "$description" --force
  else
    printf 'would apply   %-24s #%s  %s\n' "$name" "$color" "$description"
  fi
done <<< "$entries"

if $prune || ! $apply; then
  existing=""
  if $apply; then existing="$(gh label list --repo "$repo" --limit 500 --json name --jq '.[].name')"; fi
  while IFS= read -r line; do
    [ -n "$line" ] || continue
    name="$(unquote "$line")"
    if ! $apply; then
      printf 'would retire  %-24s (with --prune, if unused)\n' "$name"
      continue
    fi
    if ! grep -qxF "$name" <<< "$existing"; then
      echo "retire: '$name' not present; nothing to do"
      continue
    fi
    issues="$(gh issue list --repo "$repo" --label "$name" --state all --limit 1 --json number --jq 'length')"
    prs="$(gh pr list --repo "$repo" --label "$name" --state all --limit 1 --json number --jq 'length')"
    if [ "$issues" != "0" ] || [ "$prs" != "0" ]; then
      echo "retire: '$name' is in use; kept"
      continue
    fi
    gh label delete "$name" --repo "$repo" --yes
  done <<< "$retired"
fi

if $apply; then
  echo "applied $count label(s) to $repo$($prune && echo '; retired labels pruned where unused')"
else
  echo "dry run: $count label(s) for $repo; pass --apply to apply, --prune to retire"
fi
