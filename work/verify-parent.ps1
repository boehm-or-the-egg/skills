$ErrorActionPreference = 'Stop'
$plugin = (Resolve-Path 'outputs\writing-studio-plugin').Path
$skill = Join-Path $plugin 'skills\writing-studio'
$skillMd = Join-Path $skill 'SKILL.md'

python C:/Users/Aymen/.codex/skills/.system/skill-creator/scripts/quick_validate.py $skill
if ($LASTEXITCODE -ne 0) { throw 'quick_validate failed' }
python C:/Users/Aymen/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py $plugin
if ($LASTEXITCODE -ne 0) { throw 'validate_plugin failed' }

$expected = @(
  '.codex-plugin/plugin.json',
  'skills/writing-studio/SKILL.md',
  'skills/writing-studio/agents/openai.yaml',
  'skills/writing-studio/assets/decision-log-template.md',
  'skills/writing-studio/assets/revision-plan-template.md',
  'skills/writing-studio/assets/task-contract-template.md',
  'skills/writing-studio/references/artistic-risk.md',
  'skills/writing-studio/references/giving-feedback.md',
  'skills/writing-studio/references/interviewing.md',
  'skills/writing-studio/references/orchestration-contract.md',
  'skills/writing-studio/references/plot-engineering.md',
  'skills/writing-studio/references/review-revision.md',
  'skills/writing-studio/references/story-craft.md',
  'skills/writing-studio/references/taste-profile.md'
) | Sort-Object
$actual = Get-ChildItem -LiteralPath $plugin -Recurse -File -Force | ForEach-Object { $_.FullName.Substring($plugin.Length + 1).Replace('\','/') } | Sort-Object
$inventoryDiff = Compare-Object $expected $actual
if ($inventoryDiff) { $inventoryDiff | Out-String | Write-Output; throw 'Production inventory mismatch' }
Write-Output "Expected files: $($actual.Count)/$($expected.Count)"

$skillLines = (Get-Content -LiteralPath $skillMd).Count
if ($skillLines -ge 500) { throw 'SKILL.md must stay under 500 lines' }
Write-Output "SKILL.md lines: $skillLines"

$skillText = [System.IO.File]::ReadAllText($skillMd)
$frontmatter = [regex]::Match($skillText, '(?s)\A---\r?\n(.*?)\r?\n---\r?\n')
if (-not $frontmatter.Success) { throw 'Missing frontmatter' }
$frontmatterKeys = [regex]::Matches($frontmatter.Groups[1].Value, '(?m)^([A-Za-z0-9_-]+):') | ForEach-Object { $_.Groups[1].Value }
if (($frontmatterKeys -join ',') -ne 'name,description') { throw "Unexpected frontmatter fields: $($frontmatterKeys -join ',')" }
if ($frontmatter.Groups[1].Value -notmatch '(?m)^name: writing-studio$') { throw 'Skill name mismatch' }
Write-Output 'Frontmatter fields: name, description only'

$directReferences = [regex]::Matches($skillText, 'references/[a-z0-9-]+\.md') | ForEach-Object { $_.Value } | Sort-Object -Unique
if ($directReferences.Count -ne 8) { throw "Expected 8 direct references, found $($directReferences.Count)" }
foreach ($reference in $directReferences) { if (-not (Test-Path -LiteralPath (Join-Path $skill $reference))) { throw "Missing direct reference: $reference" } }
Write-Output "Direct references: $($directReferences.Count)/8"

$markdownFiles = Get-ChildItem -LiteralPath $skill -Recurse -File -Filter '*.md'
foreach ($markdownFile in $markdownFiles) {
  $markdownText = [System.IO.File]::ReadAllText($markdownFile.FullName)
  foreach ($link in [regex]::Matches($markdownText, '\[[^\]]*\]\(([^)]+)\)')) {
    $target = $link.Groups[1].Value.Split('#')[0]
    if ($target -and $target -notmatch '^[a-z]+://' -and -not (Test-Path -LiteralPath (Join-Path $markdownFile.DirectoryName $target))) { throw "Broken Markdown link in $($markdownFile.FullName): $target" }
  }
}
Write-Output 'Internal Markdown links: all resolve'

$manifest = Get-Content -Raw -LiteralPath (Join-Path $plugin '.codex-plugin\plugin.json') | ConvertFrom-Json
$topFields = $manifest.PSObject.Properties.Name -join ','
$interfaceFields = $manifest.interface.PSObject.Properties.Name -join ','
$authorFields = $manifest.author.PSObject.Properties.Name -join ','
if ($manifest.name -ne 'writing-studio-plugin' -or $manifest.version -ne '0.1.0' -or $manifest.skills -ne './skills/' -or $topFields -ne 'name,version,description,author,keywords,skills,interface' -or $authorFields -ne 'name' -or $interfaceFields -ne 'displayName,shortDescription,longDescription,developerName,category,capabilities,defaultPrompt') { throw 'Manifest identity or field shape mismatch' }
Write-Output 'Manifest identity and approved field shape: valid'

$openaiYaml = [System.IO.File]::ReadAllText((Join-Path $skill 'agents\openai.yaml'))
if (-not $openaiYaml.Contains('Use $writing-studio to develop this story while preserving my intent and voice.')) { throw 'UI prompt literal mismatch' }
Write-Output 'UI prompt literal: valid'

$productionTexts = @($actual | ForEach-Object { [System.IO.File]::ReadAllText((Join-Path $plugin $_)) })
$allProductionText = [string]::Join([Environment]::NewLine, $productionTexts)
if ($allProductionText -match 'TBD|TODO|FIXME|PLACEHOLDER|\[TODO:') { throw "Placeholder match: $($Matches[0])" }
Write-Output 'Placeholder scan: no matches'

$forbiddenPattern = '(?i)https?://|\bmarketplace\b|\binstallation\b|\bMCP server\b|\bapp manifest\b|\bicon\b|\blicense\b|\bproduct gate\b|(?m)^\s*(hooks?|apps?|url)\s*:'
if ($allProductionText -match $forbiddenPattern) { throw "Forbidden metadata/content match: $($Matches[0])" }
Write-Output 'Forbidden metadata/content scan: no matches'

$admiredWorks = @('The Memory of Love','Requiem for a Dream','The Catcher in the Rye','Oldboy','Memories of Murder','Blade Runner','Mushishi','Monster')
foreach ($work in $admiredWorks) { if ($allProductionText.IndexOf($work, [System.StringComparison]::OrdinalIgnoreCase) -ge 0) { throw "Named admired-work match: $work" } }
Write-Output 'Named admired-work scan: no matches'

if ($allProductionText -match '(references|assets)\\') { throw "Backslash internal path match: $($Matches[0])" }
Write-Output 'Forward-slash path scan: clean'
Write-Output 'Verification status: PASS'
Write-Output 'Final file inventory:'
$actual | ForEach-Object { Write-Output "- $_" }
