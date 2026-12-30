# =============================================================
# electrical-skills installer (Windows PowerShell)
# Usage:
#   ./install.ps1                  # detect platforms and install at user scope
#   .\install.ps1 -Target claude   # install for claude only
#   .\install.ps1 -Scope project   # install into the current project
# =============================================================
param(
    [string]$Target = "all",   # claude|codex|cursor|gemini|copilot|opencode|agents|all
    [string]$Scope  = "user"   # user|project
)

$ErrorActionPreference = "Stop"
$RepoDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillsSrc = Join-Path $RepoDir "skills"
$HomeDir = if ($env:USERPROFILE) { $env:USERPROFILE } else { $HOME }

$UserDirs = @{
    claude    = Join-Path $HomeDir ".claude\skills"
    codex     = Join-Path $HomeDir ".codex\skills"
    cursor    = Join-Path $HomeDir ".cursor\skills"
    gemini    = Join-Path $HomeDir ".gemini\skills"
    copilot   = Join-Path $HomeDir ".copilot\skills"
    opencode  = Join-Path $HomeDir ".config\opencode\skills"
    agents    = Join-Path $HomeDir ".agents\skills"
}
$ProjectDirs = @{
    claude    = ".claude\skills"
    codex     = ".codex\skills"
    cursor    = ".cursor\skills"
    gemini    = ".gemini\skills"
    copilot   = ".github\skills"
    opencode  = ".opencode\skills"
    agents    = ".agents\skills"
}

$Platforms = @("claude","codex","cursor","gemini","copilot","opencode","agents")
if ($Target -ne "all") {
    if (-not $UserDirs.ContainsKey($Target)) {
        Write-Host "错误: 未知平台 '$Target'，可选: $($Platforms -join ', ')" -ForegroundColor Red
        exit 1
    }
    $Platforms = @($Target)
}

if (-not (Test-Path $SkillsSrc)) {
    Write-Host "错误: 找不到技能目录 $SkillsSrc" -ForegroundColor Red
    exit 1
}

$count = 0
foreach ($platform in $Platforms) {
    $dest = if ($Scope -eq "project") { $ProjectDirs[$platform] } else { $UserDirs[$platform] }
    New-Item -ItemType Directory -Force -Path $dest | Out-Null
    Get-ChildItem -Path $SkillsSrc -Directory | ForEach-Object {
        $skillName = $_.Name
        Copy-Item -Recurse -Force $_.FullName (Join-Path $dest $skillName)
        $count++
    }
    Write-Host "[OK] $platform -> $dest"
}

Write-Host "完成：共安装 $count 个技能到 $($Platforms.Count) 个平台（scope=$Scope）"
Write-Host "提示：Claude Code 2.1+ 支持热加载；其他工具如未生效请重启会话。"

