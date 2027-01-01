# =============================================================
# electrical-skills installer (Windows PowerShell)
# Usage:
#   .\install.ps1                       # install into platforms that already exist on this machine
#   .\install.ps1 -Target claude        # install for claude only
#   .\install.ps1 -Scope project        # install into the current project
#   .\install.ps1 -DryRun               # show what would be done, touch nothing
#   .\install.ps1 -Ref v0.14.0          # install a tagged release (verifies SHA256SUMS)
#   .\install.ps1 -Profile nec          # silent profile: iec(default)|gb|nec|en|skip
#   $env:ELECTRICAL_SKILLS_PROFILE='iec'; .\install.ps1   # silent profile (alias for -Profile)
# One-liner (outside a clone the script downloads the ref by itself):
#   irm https://raw.githubusercontent.com/hsinbsj/electrical-skills/main/install.ps1 | iex
# =============================================================
param(
    [string]$Target = "",      # claude|codex|cursor|gemini|copilot|opencode|agents|all (空 = 自动检测已存在平台)
    [string]$Scope  = "user",  # user|project
    [string]$Ref    = "main",  # main 或版本标签（如 v0.14.0）
    [ValidateSet("iec", "gb", "nec", "en", "skip")]
    [string]$Profile = "",     # 空 = 环境变量或沿用已安装的 PROFILE.md，否则交互选择
    [switch]$DryRun,
    [switch]$NoVerify
)

$ErrorActionPreference = "Stop"
$RepoSlug = "hsinbsj/electrical-skills"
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
    $isTag = $Ref -match '^v\d'
    $zipName = "electrical-skills-$Ref.zip"
    if ($isTag) {
        $url = "https://github.com/$RepoSlug/releases/download/$Ref/$zipName"
    } else {
        $url = "https://github.com/$RepoSlug/archive/refs/heads/$Ref.zip"
    }
    $tmp = Join-Path ([System.IO.Path]::GetTempPath()) ("electrical-skills-" + [Guid]::NewGuid().ToString("N"))
    New-Item -ItemType Directory -Force -Path $tmp | Out-Null
    $zip = Join-Path $tmp "repo.zip"
    Write-Host "本地未找到 skills/ 目录（可能是管道方式运行），下载 $Ref 源码……"
    try {
        Invoke-WebRequest -Uri $url -OutFile $zip -UseBasicParsing
    } catch {
        Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
        throw "下载失败: $($_.Exception.Message)。可先 git clone https://github.com/$RepoSlug.git 后在仓库目录运行 .\install.ps1"
    }

    if ($isTag) {
        if ($NoVerify) {
            Write-Host "警告: 已指定 -NoVerify，跳过 $Ref 的 SHA256 校验"
        } else {
            $sumsUrl = "https://github.com/$RepoSlug/releases/download/$Ref/SHA256SUMS"
            $sumsPath = Join-Path $tmp "SHA256SUMS"
            try {
                Invoke-WebRequest -Uri $sumsUrl -OutFile $sumsPath -UseBasicParsing
            } catch {
                Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
                throw "无法获取 $Ref 的 SHA256SUMS；如确需跳过校验请加 -NoVerify"
            }
            $want = $null
            foreach ($line in Get-Content -Path $sumsPath) {
                $parts = $line.Trim() -split '\s+'
                if ($parts.Count -ge 2 -and ($parts[1] -eq $zipName -or $parts[1] -eq "*$zipName")) {
                    $want = $parts[0].ToLower()
                    break
                }
            }
            if (-not $want) {
                Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
                throw "SHA256SUMS 中没有 $zipName 的记录"
            }
            $got = (Get-FileHash -Path $zip -Algorithm SHA256).Hash.ToLower()
            if ($want -ne $got) {
                Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
                throw "$zipName 校验失败（期望 $want，实际 $got），已中止安装"
            }
            Write-Host "校验通过: $zipName sha256=$got"
        }
    } else {
        Write-Host "提示: -Ref $Ref 为主分支/非版本标签，不做校验和校验；要可复现安装请用 -Ref vX.Y.Z"
    }

    try {
        Expand-Archive -Path $zip -DestinationPath $tmp -Force
    } catch {
        Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
        throw "源码包解压失败: $($_.Exception.Message)"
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
if ($Target -eq "") {
    # 默认：只装本机已存在的平台目录（判断其父目录是否存在，如 ~/.claude）
    $detected = @()
    foreach ($p in $Platforms) {
        $d = if ($Scope -eq "project") { $ProjectDirs[$p] } else { $UserDirs[$p] }
        $parent = Split-Path -Parent $d
        if ($parent -and (Test-Path $parent)) { $detected += $p }
    }
    if ($detected.Count -gt 0) {
        $Platforms = $detected
        Write-Host "检测到已安装平台: $($Platforms -join ', ')（可用 -Target 指定其他平台，-Target all 装全部）"
    } else {
        $Platforms = @("agents")
        Write-Host "未检测到已安装的 AI 助手平台目录，默认安装到通用 agents 目录；如需其他平台请用 -Target 指定"
    }
} elseif ($Target -ne "all") {
    if (-not $UserDirs.ContainsKey($Target)) {
        throw "未知平台 '$Target'，可选: $($Platforms -join ', ')"
    }
    $Platforms = @($Target)
}

# ---------- 升级沿用已安装的标准体系（必须在清理 PROFILE.md 前读取） ----------
$EffectiveProfile = if ($Profile) { $Profile } else { $env:ELECTRICAL_SKILLS_PROFILE }
$SavedProfile = ""
if (-not $EffectiveProfile) {
    foreach ($platform in $Platforms) {
        $dest = if ($Scope -eq "project") { $ProjectDirs[$platform] } else { $UserDirs[$platform] }
        $profileFile = Join-Path $dest "electrical-skills-standards\PROFILE.md"
        if (Test-Path $profileFile) {
            $text = Get-Content -Raw -Encoding UTF8 $profileFile
            if ($text -match '当前体系\*\*[:：]\s*([a-z]+)') {
                $candidate = $Matches[1].ToLowerInvariant()
                if ($candidate -in @("iec", "gb", "nec", "en", "skip")) { $SavedProfile = $candidate; break }
            }
        }
    }
}

if (-not (Test-Path $SkillsSrc)) {
    $SkillsSrc = Get-SkillsFromGitHub
}

try {
    $count = 0
    foreach ($platform in $Platforms) {
        $dest = if ($Scope -eq "project") { $ProjectDirs[$platform] } else { $UserDirs[$platform] }
        if ($DryRun) {
            Write-Host "[DRY-RUN] $platform -> $dest"
        } else {
            New-Item -ItemType Directory -Force -Path $dest | Out-Null
        }
        Get-ChildItem -Path $SkillsSrc -Directory | ForEach-Object {
            # 注意：PowerShell 变量名不区分大小写，此处不能叫 $target（会覆盖参数 $Target）
            $destSkill = Join-Path $dest $_.Name
            if ($DryRun) {
                Write-Host "  [DRY-RUN] 同步技能 $($_.Name)（先清理旧目录再复制）"
            } else {
                # 幂等安装：先移除已安装的同名技能目录，再整目录复制，避免残留旧文件或嵌套
                if (Test-Path $destSkill) { Remove-Item -Recurse -Force $destSkill }
                Copy-Item -Recurse -Force $_.FullName $destSkill
            }
            $count++
        }
        $stdSrc = if ($SkillsSrc) { Join-Path (Split-Path -Parent $SkillsSrc) "standards" } else { $null }
        $stdDest = Join-Path $dest "electrical-skills-standards"
        if ($DryRun) {
            Write-Host "  [DRY-RUN] 同步 standards -> $stdDest"
        } elseif ($stdSrc -and (Test-Path $stdSrc)) {
            if (Test-Path $stdDest) { Remove-Item -Recurse -Force $stdDest }
            New-Item -ItemType Directory -Force -Path $stdDest | Out-Null
            Copy-Item -Path (Join-Path $stdSrc "*") -Destination $stdDest -Force
        }
        if (-not $DryRun) { Write-Host "[OK] $platform -> $dest" }
    }
    # ---------- 标准体系选择（默认 IEC 国际参照；只改标注，绝不修改判据数值） ----------
    if (-not $DryRun -and $SkillsSrc) {
        $selScript = Join-Path (Split-Path -Parent $SkillsSrc) "scripts\select-standard.ps1"
        if (Test-Path $selScript) {
            # 注意：数组 splatting 是按位置绑定，会把 "-Scope" 当位置参数喂给 $Profile；
            # 必须用哈希表 splatting 才是命名参数绑定。
            $selArgs = @{ Scope = $Scope }
            if ($Target -and $Target -ne "all") { $selArgs["Target"] = $Target }
            if ($EffectiveProfile) {
                $selArgs["Profile"] = $EffectiveProfile; $selArgs["Yes"] = $true
            } elseif ($SavedProfile) {
                Write-Host "沿用已安装的标准体系: $SavedProfile"
                $selArgs["Profile"] = $SavedProfile; $selArgs["Yes"] = $true
            }
            try { & $selScript @selArgs } catch {
                Write-Host "标准体系标注失败（可稍后手动重跑 scripts\select-standard.ps1）：$($_.Exception.Message)"
            }
        } else {
            Write-Host "提示: 未找到 select-standard.ps1，跳过标准体系选择（默认参照 IEC 国际）。"
        }
    }
    if ($DryRun) {
        Write-Host "完成（dry-run，未写入任何文件）：将安装 $count 个技能到 $($Platforms.Count) 个平台（scope=$Scope）"
        if ($EffectiveProfile) {
            Write-Host "  [DRY-RUN] 标准体系: $EffectiveProfile（显式指定）"
        } elseif ($SavedProfile) {
            Write-Host "  [DRY-RUN] 将沿用已安装的标准体系: $SavedProfile"
        }
    } else {
        Write-Host "完成：共安装 $count 个技能到 $($Platforms.Count) 个平台（scope=$Scope）"
        Write-Host "提示：若目标工具未立即识别新技能，重启该工具会话即可。"
    }
}
finally {
    if ($TempRoot -and (Test-Path $TempRoot)) {
        Remove-Item -Recurse -Force $TempRoot -ErrorAction SilentlyContinue
    }
}
