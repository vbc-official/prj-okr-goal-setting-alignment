#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="428"
SKILL_SLUG="prj-okr-goal-setting-alignment"
REPO_URL="https://github.com/vbc-official/prj-okr-goal-setting-alignment.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Company Strategic Priorities" "Top 3-5 company-level goals or themes for the quarter."
  printf '  - %s: %s\n' "Team Mandate & Baseline Metrics" "Team's core responsibilities and current baseline KPI values."
  printf '  - %s: %s\n' "Capacity & Constraints" "Available headcount, planned PTO, and ongoing operational load."
  printf '  - %s: %s\n' "Historical Attainment" "Previous quarter's OKR scores to calibrate ambition vs. sandbagging."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Drafted team OKR set (2-3 Objectives, 2-4 KRs each) with baselines, targets, and Committed/Aspirational labels."
  printf '%s\n' "2. [ ] Guardrail counter-metrics attached to every primary efficiency or growth KR."
  printf '%s\n' "3. [ ] Cross-team dependency alignment log."
  printf '%s\n' "4. [ ] Weekly OKR check-in template with confidence scoring (0.0-1.0)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
