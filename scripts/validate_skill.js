#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
