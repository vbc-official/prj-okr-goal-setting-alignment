<#
.SYNOPSIS
PowerShell runner for standalone skill repository prj-okr-goal-setting-alignment.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/prj-okr-goal-setting-alignment'
)

$ErrorActionPreference = 'Stop'
$SkillId = '428'
$SkillSlug = 'prj-okr-goal-setting-alignment'
$RepoUrl = 'https://github.com/vbc-official/prj-okr-goal-setting-alignment.git'

$RequiredInputs = @(
    @{ Field = 'Company Strategic Priorities'; Detail = 'Top 3-5 company-level goals or themes for the quarter.' },
    @{ Field = 'Team Mandate & Baseline Metrics'; Detail = 'Team''s core responsibilities and current baseline KPI values.' },
    @{ Field = 'Capacity & Constraints'; Detail = 'Available headcount, planned PTO, and ongoing operational load.' },
    @{ Field = 'Historical Attainment'; Detail = 'Previous quarter''s OKR scores to calibrate ambition vs. sandbagging.' }
)
$Checklist = @(
    'Drafted team OKR set (2-3 Objectives, 2-4 KRs each) with baselines, targets, and Committed/Aspirational labels.',
    'Guardrail counter-metrics attached to every primary efficiency or growth KR.',
    'Cross-team dependency alignment log.',
    'Weekly OKR check-in template with confidence scoring (0.0-1.0).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Setting Measurable Quarterly OKRs Without Sandbagging or Vanity Metrics'
            Category = 'Operations, Projects & Leadership'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
