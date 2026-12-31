# =============================================================
# select-standard: 选择 electrical-skills 判据参照的标准体系（Windows PowerShell）
# Usage:
#   scripts\select-standard.ps1                        # 交互式菜单（直接回车 = 1 IEC 国际，默认）
#   scripts\select-standard.ps1 -Profile iec -Yes      # 非交互指定: iec / gb / nec / en / skip
#   scripts\select-standard.ps1 -Scope project         # 与 install.ps1 一致的 scope（user/project）
#   scripts\select-standard.ps1 -Target agents         # 只处理一个平台（默认全部已安装平台）
# 环境变量: ELECTRICAL_SKILLS_PROFILE=iec 等价于 -Profile iec -Yes
# 原则: 只插入/移除标注块与对照说明，绝不修改任何判据数值；可反复重跑（幂等）。
# =============================================================
param(
    [string]$Profile = "",   # iec|gb|nec|en|skip（空 = 交互式选择）
    [string]$Scope   = "user",  # user|project
    [string]$Target  = "",      # claude|codex|cursor|gemini|copilot|opencode|agents|all（空 = 自动检测）
    [switch]$Yes
)

$ErrorActionPreference = "Stop"
$ScriptDir = if ($PSScriptRoot) { $PSScriptRoot } else { (Get-Location).Path }
$StdSrc = Join-Path $ScriptDir "..\standards"
$HomeDir = if ($env:USERPROFILE) { $env:USERPROFILE } else { $HOME }
if ($env:ELECTRICAL_SKILLS_PROFILE -and -not $Profile) {
    $Profile = $env:ELECTRICAL_SKILLS_PROFILE
    $Yes = $true
}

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

function Get-DestFor([string]$p, [string]$sc) {
    if ($sc -eq "project") { return $ProjectDirs[$p] } else { return $UserDirs[$p] }
}

function Test-OurSkill([string]$skillDir) {
    $md = Join-Path $skillDir "SKILL.md"
    if (-not (Test-Path $md)) { return $false }
    $t = [System.IO.File]::ReadAllText($md)
    return ($t -match "本技能仅整理公开标准与经验资料供参考" -or $t -match "region-profile")
}

$BlockTexts = @{
    iec = @(
        "标准体系：IEC 国际参照（默认）",
        "等同采用 IEC 的中国标准（如电缆载流量 GB/T 16895.6-2014 ≡ IEC 60364-5-52:2009）数值与 IEC 一致，可国际参考；照明、防雷、应急照明等中国自有规范的数值仅适用于中国大陆。国际对照方向：防雷 IEC 62305、室内照明 EN 12464-1、应急照明 EN 1838 / IEC 60364-5-56。跨体系只对照标准编号、不做数值换算（对照表见安装目录 electrical-skills-standards/cross-reference.md）。切换体系：重跑 scripts/select-standard.sh（Windows: scripts/select-standard.ps1）。"
    )
    gb = @(
        "标准体系：中国大陆 GB",
        "判据数值按中国现行国家标准（GB / GB/T 及强制性工程建设规范）整理，仅适用于中国大陆；其他地区请对照 IEC / EN / NEC 等当地标准。切换体系：重跑 scripts/select-standard.sh（Windows: scripts/select-standard.ps1）。"
    )
    nec = @(
        "标准体系：北美 NEC（NFPA 70）参照",
        "本套技能整理自中国 GB / IEC 体系资料；电缆载流量等北美数值未转录，请对照 NEC（NFPA 70）及当地法规。照明、防雷、应急照明等中国规范数值仅适用于中国大陆（国际对照：防雷 IEC 62305、照明 EN 12464-1）。跨体系只对照标准编号、不做数值换算（对照表见安装目录 electrical-skills-standards/cross-reference.md）。切换体系：重跑 scripts/select-standard.sh（Windows: scripts/select-standard.ps1）。"
    )
    en = @(
        "标准体系：欧洲 EN / BS 7671 参照",
        "本套技能整理自中国 GB / IEC 体系资料；低压装置对照 BS 7671，防雷对照 IEC/EN 62305，室内照明对照 EN 12464-1，应急照明对照 EN 1838；本仓库未转录上述体系的数值。照明、防雷、应急照明等中国规范数值仅适用于中国大陆。跨体系只对照标准编号、不做数值换算（对照表见安装目录 electrical-skills-standards/cross-reference.md）。切换体系：重跑 scripts/select-standard.sh（Windows: scripts/select-standard.ps1）。"
    )
}

function New-BlockText([string]$prof) {
    $pair = $BlockTexts[$prof]
    $nl = [System.Environment]::NewLine
    return "<!-- region-profile:start -->" + $nl + "> **" + $pair[0] + "**" + $nl + "> " + $pair[1] + $nl + "<!-- region-profile:end -->"
}

function Set-SkillBlock([string]$mdPath, [string]$prof) {
    $utf8 = New-Object System.Text.UTF8Encoding($false)
    $text = [System.IO.File]::ReadAllText($mdPath)
    # 移除旧标注块（含其后紧跟的一个空行），保证幂等
    $text = [regex]::Replace($text, '(?m)^<!-- region-profile:start -->\r?\n(?s:.)*?^<!-- region-profile:end -->[ \t]*\r?\n(\r?\n)?', '')
    if ($prof -eq "gb") {
        [System.IO.File]::WriteAllText($mdPath, $text, $utf8)
        return $true
    }
    $lines = New-Object "System.Collections.Generic.List[string]"
    foreach ($l in ($text -split "\r?\n")) { $lines.Add($l) }
    $blockLines = New-Object "System.Collections.Generic.List[string]"
    foreach ($l in ((New-BlockText $prof) -split "\r?\n")) { $blockLines.Add($l) }

    $idx = -1
    for ($i = 0; $i -lt $lines.Count; $i++) {
        if ($lines[$i] -match '^> \*\*免责声明\*\*') { $idx = $i; break }
    }
    if ($idx -lt 0) {
        for ($i = 0; $i -lt $lines.Count; $i++) {
            if ($lines[$i] -match '^# ') { $idx = $i; break }
        }
    }
    if ($idx -lt 0) { throw "SKILL.md 中既没有免责声明行也没有标题行: $mdPath" }

    $out = New-Object "System.Collections.Generic.List[string]"
    $i = 0
    while ($i -lt $lines.Count) {
        $out.Add($lines[$i])
        if ($i -eq $idx) {
            $out.Add("")
            foreach ($b in $blockLines) { $out.Add($b) }
            $out.Add("")
            $j = $i + 1
            while ($j -lt $lines.Count -and $lines[$j] -match '^\s*$') { $j++ }
            $i = $j
            continue
        }
        $i++
    }
    [System.IO.File]::WriteAllText($mdPath, ($out -join "`r`n"), $utf8)
    return $true
}

# ---------- 体系解析（默认 IEC 国际） ----------
if (-not $Profile) {
    if ($Yes) {
        $Profile = "iec"
        Write-Host "未指定 -Profile，采用默认体系: iec（IEC 国际参照）"
    } else {
        # [Environment]::UserInteractive 在无窗口站的宿主里也可能为 true；
        # Read-Host 不可用（非交互宿主）时按非交互处理：跳过并提示。
        try {
            Write-Host ""
            Write-Host "请选择判据参照的标准体系（直接回车 = 1）:"
            Write-Host "  [1] IEC 国际（默认，全球通用）"
            Write-Host "  [2] 中国大陆 GB（仓库基线）"
            Write-Host "  [3] 北美 NEC / NFPA 70"
            Write-Host "  [4] 欧洲 EN / BS 7671"
            Write-Host "  [5] 跳过（不改动，可稍后重跑本脚本）"
            $ans = Read-Host "选择 [1-5]"
            switch ($ans) {
                { $_ -eq "" -or $_ -eq "1" } { $Profile = "iec" }
                "2" { $Profile = "gb" }
                "3" { $Profile = "nec" }
                "4" { $Profile = "en" }
                "5" { Write-Host "已跳过，未做任何改动。"; exit 0 }
                default { throw "无效选择 '$ans'" }
            }
        } catch {
            Write-Host "提示: 非交互环境且未指定体系，跳过标准体系选择（默认参照 IEC 国际）。可重跑 scripts\select-standard.ps1 选择。"
            exit 0
        }
    }
}

if ($BlockTexts.Keys -notcontains $Profile) {
    throw "-Profile 只接受 iec / gb / nec / en / skip，当前为 '$Profile'"
}
if ($Profile -eq "skip") { Write-Host "已跳过，未做任何改动。"; exit 0 }
if ($Scope -ne "user" -and $Scope -ne "project") { throw "-Scope 只接受 user 或 project，当前为 '$Scope'" }

$platforms = @("claude", "codex", "cursor", "gemini", "copilot", "opencode", "agents")
if ($Target -and $Target -ne "all") {
    if ($platforms -notcontains $Target) { throw "未知平台 '$Target'，可选: $($platforms -join ', ') / all" }
    $platforms = @($Target)
} elseif (-not $Target) {
    $detected = @()
    foreach ($p in $platforms) {
        $d = Get-DestFor $p $Scope
        if ($d -and (Test-Path $d)) {
            foreach ($s in (Get-ChildItem -Path $d -Directory -ErrorAction SilentlyContinue)) {
                if (Test-OurSkill $s.FullName) { $detected += $p; break }
            }
        }
    }
    if ($detected.Count -eq 0) {
        throw "未在任何平台目录找到本仓库技能（scope=$Scope）。请先用 install.ps1 安装，或用 -Target/-Scope 指定位置。"
    }
    $platforms = $detected
}

$stamp = Get-Date -Format "yyyy-MM-dd HH:mm"
$platformList = $platforms -join ", "
$changedTotal = 0

foreach ($p in $platforms) {
    $dest = Get-DestFor $p $Scope
    if (-not $dest) { continue }
    # 关键：PS 5.1 下 [System.IO.File] 系列按"进程 CWD"解析相对路径，而 Set-Location 只改 PS 位置；
    # 必须先把目录转成绝对路径，否则会写错位置（PS 位置 vs 进程 CWD 不一致）。
    if (-not [System.IO.Path]::IsPathRooted($dest)) {
        $dest = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($dest)
    }
    if (-not (Test-Path $dest)) {
        Write-Host "跳过 ${p}: 目录不存在 $dest"
        continue
    }
    $stdDest = Join-Path $dest "electrical-skills-standards"
    New-Item -ItemType Directory -Force -Path $stdDest | Out-Null
    if (Test-Path (Join-Path $StdSrc "cross-reference.md")) {
        Copy-Item -Force (Join-Path $StdSrc "cross-reference.md") (Join-Path $stdDest "cross-reference.md")
    }

    $count = 0
    foreach ($s in (Get-ChildItem -Path $dest -Directory)) {
        if (-not (Test-OurSkill $s.FullName)) { continue }
        Set-SkillBlock -mdPath (Join-Path $s.FullName "SKILL.md") -prof $Profile | Out-Null
        $count++
    }

    $profileMd = @"
# electrical-skills 标准体系选择记录

- **当前体系**：$Profile
- **设置时间**：$stamp
- **设置范围**：scope=$Scope；平台：$platformList
- **切换方式**：重跑 ``scripts\select-standard.ps1``（macOS/Linux: ``scripts/select-standard.sh``）
- 体系含义与对照方向见本目录 ``cross-reference.md``；该选择只影响标注与对照说明，不影响任何判据数值。
"@
    [System.IO.File]::WriteAllText((Join-Path $stdDest "PROFILE.md"), $profileMd, (New-Object System.Text.UTF8Encoding($false)))

    Write-Host "[OK] $p -> $dest（$count 个技能标注为 $Profile）"
    $changedTotal += $count
}

if ($Profile -eq "gb") {
    Write-Host "完成：已恢复中国大陆 GB 基线（移除体系标注块），共处理 $changedTotal 个技能。"
} else {
    Write-Host "完成：已按 $Profile 体系标注 $changedTotal 个技能（未改动任何判据数值）。"
}
Write-Host "提示：AI 助手需重启会话才会重新读取 SKILL.md。"
