#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
TARGET="$PWD"; DRY_RUN=false; FORCE=false; NO_SKILLS=false
usage() { printf 'Usage: %s [--dir PATH] [--dry-run] [--force] [--no-skills]\n' "$0"; }
while (($#)); do
  case "$1" in
    --dir) (($# >= 2)) || { echo 'ERROR: --dir requires a path.' >&2; exit 2; }; TARGET="$2"; shift 2 ;;
    --dry-run) DRY_RUN=true; shift ;;
    --force) FORCE=true; shift ;;
    --no-skills) NO_SKILLS=true; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "ERROR: Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
done
[[ -d "$TARGET" ]] || { echo "ERROR: Target directory does not exist: $TARGET" >&2; exit 1; }
MANIFEST="$SCRIPT_DIR/MANIFEST.json"
[[ -f "$MANIFEST" ]] || { echo "ERROR: Missing manifest: $MANIFEST" >&2; exit 1; }
if command -v jq >/dev/null 2>&1; then
  mapfile -t GROUPS < <(jq -r '.directories | keys[]' "$MANIFEST")
else
  GROUPS=(commands workflows knowledge-base tutorials)
fi
COPIED=0; SKIPPED=0
printf '\nHermes Design Agent installer\nTarget: %s\nMode: %s\n\n' "$TARGET" "$([[ "$DRY_RUN" == true ]] && echo 'DRY RUN' || echo 'INSTALL')"
for group in "${GROUPS[@]}"; do
  if command -v jq >/dev/null 2>&1; then
    destrel="$(jq -r --arg g "$group" '.directories[$g].target // empty' "$MANIFEST")"
    mapfile -t files < <(jq -r --arg g "$group" '.directories[$g].files[]' "$MANIFEST")
  else
    case "$group" in
      commands) destrel='.commands'; files=(brand-master.md logo-pro.md palette-pro.md visual-system.md ui-selector.md audit.md) ;;
      workflows) destrel='.workflows'; files=(logo-design-leon-lin.md ui-ux-professional.md complete-branding-project.md social-media-automation.md website-redesign.md) ;;
      knowledge-base) destrel='.skills/knowledge-base'; files=(video-references.md master-skill-index.md ui-library-decision-tree.md anti-slop-ban-list.md) ;;
      tutorials) destrel='.skills/tutorials'; files=(how-to-use-cook.md how-to-use-impeccable.md how-to-use-taste-skill.md) ;;
      *) echo "WARNING: Unsupported manifest group $group; skipping." >&2; continue ;;
    esac
  fi
  if [[ -z "${destrel:-}" || "$destrel" == /* || "$destrel" == *'..'* ]]; then
    echo "ERROR: Unsafe or missing target for manifest group $group: $destrel" >&2; exit 1
  fi
  for file in "${files[@]}"; do
    src="$SCRIPT_DIR/$group/$file"; dest="$TARGET/$destrel/$file"
    [[ -f "$src" ]] || { echo "ERROR: Manifest file missing: $src" >&2; exit 1; }
    if [[ -e "$dest" && "$FORCE" != true ]]; then printf 'SKIP   %s (exists; use --force to back up and replace)\n' "$dest"; ((SKIPPED+=1)); continue; fi
    printf '%-6s %s\n' "$([[ "$DRY_RUN" == true ]] && echo PLAN || echo COPY)" "$dest"
    if [[ "$DRY_RUN" != true ]]; then
      mkdir -p "$(dirname -- "$dest")"
      if [[ -e "$dest" ]]; then backup="$dest.bak.$(date +%Y%m%d%H%M%S)"; cp -p -- "$dest" "$backup"; printf 'BACKUP %s\n' "$backup"; fi
      cp -- "$src" "$dest"
    fi
    ((COPIED+=1))
  done
done
printf '\nExternal skill install commands (review package identity before running):\n'
if [[ "$NO_SKILLS" == true ]]; then echo '  Skill listing suppressed by --no-skills.'
elif command -v jq >/dev/null 2>&1; then
  while IFS='|' read -r id install status; do printf '  %-22s %s [%s]\n' "$id" "$install" "$([[ "$status" == UNVERIFIED ]] && echo 'needs verification' || echo "$status")"; done < <(jq -r '.external_skills[] | [.id,.install,.status] | join("|")' "$MANIFEST")
else
  printf '  %-22s %s [needs verification]\n' '@cook' 'npx skills@latest add TODO/VERIFY-cook'
  printf '  %-22s %s [needs verification]\n' '@taste-skill' 'npx skills@latest add TODO/VERIFY-taste-skill'
  printf '  %-22s %s [needs verification]\n' '@impeccable' 'npx skills@latest add TODO/VERIFY-impeccable'
  printf '  %-22s %s [needs verification]\n' '@pick-ui-library' 'npx skills@latest add TODO/VERIFY-pick-ui-library'
  printf '  %-22s %s [needs verification]\n' '@fontpool' 'npx skills@latest add TODO/VERIFY-fontpool'
  printf '  %-22s %s [needs verification]\n' '@algorithmic-art' 'npx skills@latest add TODO/VERIFY-algorithmic-art'
  printf '  %-22s %s [needs verification]\n' '@designer-skills' 'npx skills@latest add TODO/VERIFY-designer-skills'
  printf '  %-22s %s [needs verification]\n' '@webapp-testing' 'npx skills@latest add TODO/VERIFY-webapp-testing'
  printf '  %-22s %s [needs verification]\n' '@scrollcraft' 'npx skills@latest add TODO/VERIFY-scrollcraft'
fi
printf '\nSummary\n-------\nFiles planned/copied: %d\nFiles skipped:        %d\nSkills to review:     9\n' "$COPIED" "$SKIPPED"
[[ "$DRY_RUN" != true ]] || echo 'Dry run complete; no files or directories were created.'
