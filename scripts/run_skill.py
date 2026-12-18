#!/usr/bin/env python3
"""Python runner and input validator for prj-okr-goal-setting-alignment."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "428",
  "slug": "prj-okr-goal-setting-alignment",
  "title": "Setting Measurable Quarterly OKRs Without Sandbagging or Vanity Metrics",
  "description": "Designs aligned quarterly Objectives and Key Results (OKRs) using outcome-based metrics, confidence scoring, and anti-sandbagging checks across company, department, and team levels.",
  "category": "Operations, Projects & Leadership",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Company Strategic Priorities",
      "detail": "Top 3-5 company-level goals or themes for the quarter."
    },
    {
      "field": "Team Mandate & Baseline Metrics",
      "detail": "Team's core responsibilities and current baseline KPI values."
    },
    {
      "field": "Capacity & Constraints",
      "detail": "Available headcount, planned PTO, and ongoing operational load."
    },
    {
      "field": "Historical Attainment",
      "detail": "Previous quarter's OKR scores to calibrate ambition vs. sandbagging."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Anchor to Strategic Priorities and Baseline Data",
      "actions": [
        "Review top-level company objectives and identify where the team has direct leverage.",
        "Pull baseline values for candidate metrics so targets are grounded in reality."
      ]
    },
    {
      "stepTitle": "Draft 2-3 Qualitative Objectives",
      "actions": [
        "Write each Objective as a clear, jargon-free statement of change (what is meaningfully better in 90 days).",
        "Cap at 3 Objectives per team to preserve focus."
      ]
    },
    {
      "stepTitle": "Convert Outputs into Outcome Key Results",
      "actions": [
        "Write 2-4 Key Results per Objective using the formula: 'Increase/Decrease [Metric] from [X] to [Y] by [Date]'.",
        "Replace task-based KRs ('Launch v2 dashboard') with adoption or impact metrics ('Increase weekly active dashboard usage from 22% to 55%')."
      ]
    },
    {
      "stepTitle": "Attach Guardrail Counter-Metrics and Type Labels",
      "actions": [
        "Add a paired guardrail metric where gaming is possible (e.g., pair ticket deflection rate with CSAT >= 4.5/5).",
        "Label each OKR as Committed (must hit 1.0) or Aspirational (target 0.7) and record initial confidence (1-10)."
      ]
    },
    {
      "stepTitle": "Run Alignment and Weekly Check-In Cadence",
      "actions": [
        "Cross-check dependencies with partner teams so shared KRs have explicit co-ownership.",
        "Set up a 15-minute weekly confidence check-in tracking score trajectory and blockers."
      ]
    }
  ],
  "rules": [
    "Key Result Formula: [Verb: Increase/Reduce/Maintain] + [Leading/Lagging Metric] + [From Baseline X to Target Y].",
    "OKR Cap: <= 3 Objectives per team, <= 4 Key Results per Objective.",
    "Scoring Scale: 0.0-0.3 (Red / missed), 0.4-0.6 (Yellow / partial progress), 0.7-1.0 (Green / target achieved)."
  ],
  "pitfalls": [
    "Writing binary milestone KRs ('Ship feature X') that reward shipping regardless of customer impact.",
    "Setting targets without a known baseline ('Improve retention by 20%' when current retention is unmeasured).",
    "Cascading OKRs top-down mechanically instead of letting teams propose how they best move the parent needle."
  ],
  "checklist": [
    "Drafted team OKR set (2-3 Objectives, 2-4 KRs each) with baselines, targets, and Committed/Aspirational labels.",
    "Guardrail counter-metrics attached to every primary efficiency or growth KR.",
    "Cross-team dependency alignment log.",
    "Weekly OKR check-in template with confidence scoring (0.0-1.0)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
