# =============================================================
# electrical-skills installer (Windows PowerShell)
# Usage:
#   .\install.ps1                       # install into every supported user-level skills directory
#   .\install.ps1 -Target claude        # install for claude only
#   .\install.ps1 -Scope project        # install into the current project
# One-liner (outside a clone the script downloads the main branch by itself):
#   irm https://raw.githubusercontent.com/hsinbsj/electrical-skills/main/install.ps1 | iex
# =============================================================
param(
    [string]$Target = "all",   # claude|codex|cursor|gemini|copilot|opencode|agents|all
    [string]$Scope  = "user"   # user|project
)

$ErrorActionPreference = "Stop"
$RepoSlug = "hsinbsj/electrical-skills"
$Branch   = "main"
$ScriptDir = if ($PSScriptRoot) { $PSScriptRoot } else { (Get-Location).Path }
$SkillsSrc = Join-Path $ScriptDir "skills"
$HomeDir = if ($env:USERPROFILE) { $env:USERPROFILE } else { $HOME }
$TempRoot = $null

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

function Get-SkillsFromGitHub {
    $ProgressPreference = "SilentlyContinue"
    $url = "https://github.com/$RepoSlug/archive/refs/heads/$Branch.zip"
    $tmp = Join-Path ([System.IO.Path]::GetTempPath()) ("electrical-skills-" + [Guid]::NewGuid().ToString("N"))
    New-Item -ItemType Directory -Force -Path $tmp | Out-Null
    $zip = Join-Path $tmp "repo.zip"
    Write-Host "本地未找到 skills/ 目录（可能是管道方式运行），下载 $Branch 分支源码……"
    try {
        Invoke-WebRequest -Uri $url -OutFile $zip -UseBasicParsing
        Expand-Archive -Path $zip -DestinationPath $tmp -Force
    } catch {
        Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
        throw "下载失败: $($_.Exception.Message)。可先 git clone https://github.com/$RepoSlug.git 后在仓库目录运行 .\install.ps1"
    }
    $found = $null
    foreach ($d in Get-ChildItem -Path $tmp -Directory) {
        $candidate = Join-Path $d.FullName "skills"
        if (Test-Path $candidate) { $found = $candidate; break }
    }
    if (-not $found) {
        Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
        throw "下载的源码包里没有 skills/ 目录"
    }
    $script:TempRoot = $tmp
    return $found
}

$Platforms = @("claude","codex","cursor","gemini","copilot","opencode","agents")
if ($Target -ne "all") {
    if (-not $UserDirs.ContainsKey($Target)) {
        throw "未知平台 '$Target'，可选: $($Platforms -join ', ')"
    }
    $Platforms = @($Target)
}

if (-not (Test-Path $SkillsSrc)) {
    $SkillsSrc = Get-SkillsFromGitHub
}

try {
    $count = 0
    foreach ($platform in $Platforms) {
        $dest = if ($Scope -eq "project") { $ProjectDirs[$platform] } else { $UserDirs[$platform] }
        New-Item -ItemType Directory -Force -Path $dest | Out-Null
        Get-ChildItem -Path $SkillsSrc -Directory | ForEach-Object {
            $target = Join-Path $dest $_.Name
            # 覆盖旧版本：先移除已安装的同名技能目录，避免重复安装嵌套或残留旧文件
            if (Test-Path $target) { Remove-Item -Recurse -Force $target }
            Copy-Item -Recurse -Force $_.FullName $target
            $count++
        }
        Write-Host "[OK] $platform -> $dest"
    }
    Write-Host "完成：共安装 $count 个技能到 $($Platforms.Count) 个平台（scope=$Scope）"
    Write-Host "提示：若目标工具未立即识别新技能，重启该工具会话即可。"
}
finally {
    if ($TempRoot -and (Test-Path $TempRoot)) {
        Remove-Item -Recurse -Force $TempRoot -ErrorAction SilentlyContinue
    }
}
