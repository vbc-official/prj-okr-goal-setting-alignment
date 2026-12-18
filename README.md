# Setting Measurable Quarterly OKRs Without Sandbagging or Vanity Metrics (Thiết lập OKR quý đo lường được, tránh chỉ số ảo và hạ chuẩn)

> **Category / Danh mục:** Operations, Projects & Leadership | **Repository:** `vbc-official/prj-okr-goal-setting-alignment` | **License:** MIT

- **EN:** Designs aligned quarterly Objectives and Key Results (OKRs) using outcome-based metrics, confidence scoring, and anti-sandbagging checks across company, department, and team levels.
- **VI:** **Thiết lập OKR quý đo lường được, tránh chỉ số ảo và hạ chuẩn** - Thiết kế hệ thống OKR quý liên kết đa cấp dựa trên kết quả đầu ra thực chất, chấm điểm độ tin cậy và kiểm tra chống hạ thấp mục tiêu.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Setting Measurable Quarterly OKRs Without Sandbagging or Vanity Metrics** (**Thiết lập OKR quý đo lường được, tránh chỉ số ảo và hạ chuẩn**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Preparing quarterly or annual planning cycles where teams need crisp, measurable alignment to company priorities.
- Auditing existing OKRs that read like a to-do list of shipped features rather than measurable business outcomes.
- Fixing a culture of sandbagging (100% green scores every quarter) or unachievable stretch goals that demotivate teams.

**Sample Prompts (EN / VI):**
- *"Use `prj-okr-goal-setting-alignment` to execute Setting Measurable Quarterly OKRs Without Sandbagging or Vanity Metrics for my current project."*
- *"Áp dụng skill `prj-okr-goal-setting-alignment` (Thiết lập OKR quý đo lường được, tránh chỉ số ảo và hạ chuẩn) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Setting Measurable Quarterly OKRs Without Sandbagging or Vanity Metrics."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Objectives state qualitative direction and inspiration; Key Results state quantitative, verifiable outcomes - never tasks.
- Pair every growth or speed Key Result with a counter-metric (guardrail) to prevent gaming quality, reliability, or margin.
- Aim for 70% average attainment on aspirational OKRs and 100% on committed OKRs, labeling each explicitly.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Company Strategic Priorities** | Top 3-5 company-level goals or themes for the quarter. |
| **Team Mandate & Baseline Metrics** | Team's core responsibilities and current baseline KPI values. |
| **Capacity & Constraints** | Available headcount, planned PTO, and ongoing operational load. |
| **Historical Attainment** | Previous quarter's OKR scores to calibrate ambition vs. sandbagging. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Company Strategic Priorities": "<Top 3-5 company-level goals or themes for the qu>",
  "Team Mandate & Baseline Metrics": "<Team's core responsibilities and current baselin>",
  "Capacity & Constraints": "<Available headcount, planned PTO, and ongoing op>",
  "Historical Attainment": "<Previous quarter's OKR scores to calibrate ambit>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Anchor to Strategic Priorities and Baseline Data
  - Review top-level company objectives and identify where the team has direct leverage.
  - Pull baseline values for candidate metrics so targets are grounded in reality.

### Step 2: Draft 2-3 Qualitative Objectives
  - Write each Objective as a clear, jargon-free statement of change (what is meaningfully better in 90 days).
  - Cap at 3 Objectives per team to preserve focus.

### Step 3: Convert Outputs into Outcome Key Results
  - Write 2-4 Key Results per Objective using the formula: 'Increase/Decrease [Metric] from [X] to [Y] by [Date]'.
  - Replace task-based KRs ('Launch v2 dashboard') with adoption or impact metrics ('Increase weekly active dashboard usage from 22% to 55%').

### Step 4: Attach Guardrail Counter-Metrics and Type Labels
  - Add a paired guardrail metric where gaming is possible (e.g., pair ticket deflection rate with CSAT >= 4.5/5).
  - Label each OKR as Committed (must hit 1.0) or Aspirational (target 0.7) and record initial confidence (1-10).

### Step 5: Run Alignment and Weekly Check-In Cadence
  - Cross-check dependencies with partner teams so shared KRs have explicit co-ownership.
  - Set up a 15-minute weekly confidence check-in tracking score trajectory and blockers.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Key Result Formula: [Verb: Increase/Reduce/Maintain] + [Leading/Lagging Metric] + [From Baseline X to Target Y].
- OKR Cap: <= 3 Objectives per team, <= 4 Key Results per Objective.
- Scoring Scale: 0.0-0.3 (Red / missed), 0.4-0.6 (Yellow / partial progress), 0.7-1.0 (Green / target achieved).

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Writing binary milestone KRs ('Ship feature X') that reward shipping regardless of customer impact.
- [!] Setting targets without a known baseline ('Improve retention by 20%' when current retention is unmeasured).
- [!] Cascading OKRs top-down mechanically instead of letting teams propose how they best move the parent needle.

### Verification Checklist
- [ ] Drafted team OKR set (2-3 Objectives, 2-4 KRs each) with baselines, targets, and Committed/Aspirational labels.
- [ ] Guardrail counter-metrics attached to every primary efficiency or growth KR.
- [ ] Cross-team dependency alignment log.
- [ ] Weekly OKR check-in template with confidence scoring (0.0-1.0).

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/prj-okr-goal-setting-alignment.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\prj-okr-goal-setting-alignment` (Windows) or `~/.gemini/config/plugins/prj-okr-goal-setting-alignment` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/prj-okr-goal-setting-alignment/` into `.agents/skills/prj-okr-goal-setting-alignment` or `.claude/skills/prj-okr-goal-setting-alignment`.

### Repository Layout / Cấu trúc tệp
```text
prj-okr-goal-setting-alignment/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/prj-okr-goal-setting-alignment/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
