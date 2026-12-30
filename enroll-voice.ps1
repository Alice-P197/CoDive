<#
  enroll-voice.ps1 — 声纹录入引导（CoDive）
  为什么：CoDive 靠声纹认人——只有登记过的人说话才会被当成你（OWNER）送进对话；没登记时谁说话都当背景（bg）。
  用法：
    powershell -ExecutionPolicy Bypass -File .\enroll-voice.ps1                      # 默认名字「我」，录 6 秒
    powershell -ExecutionPolicy Bypass -File .\enroll-voice.ps1 -Name 我 -Seconds 10   # 录 10 秒
    powershell -ExecutionPolicy Bypass -File .\enroll-voice.ps1 -Name 我 -Wav D:\a.wav # 用已有录音
    powershell -ExecutionPolicy Bypass -File .\enroll-voice.ps1 -List                 # 看已登记的人
    powershell -ExecutionPolicy Bypass -File .\enroll-voice.ps1 -Remove 我            # 删除
#>
param(
  [string]$Name = '我',
  [int]$Seconds = 6,
  [string]$Wav = '',
  [string]$Remove = '',
  [switch]$List
)
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$tool = Join-Path $root 'tools\voice-call'
$enrollJs = Join-Path $tool 'enroll.js'
$voiceTrain = Join-Path $tool 'voice_train.py'
function Need($n, $h) { if (-not (Get-Command $n -ErrorAction SilentlyContinue)) { Write-Error "缺少 $n。$h"; exit 1 } }

if ($List) { Need node '装 Node.js 18+'; & node $enrollJs list; exit $LASTEXITCODE }
if ($Remove) { Need node '装 Node.js 18+'; & node $enrollJs remove $Remove; & node $enrollJs list; exit $LASTEXITCODE }

Write-Host ''
Write-Host '=== CoDive 声纹录入引导 ==='
Write-Host 'CoDive 靠声纹认人：只有登记过的人说话才被当成你（OWNER）送进对话；没登记时谁说话都当背景。'
Write-Host ''

$wavPath = $Wav
if (-not $wavPath) {
  Need python '装 Python 3.10+ 并勾选 Add to PATH'
  $rt = Join-Path $tool 'runtime'
  New-Item -ItemType Directory -Force -Path $rt | Out-Null
  $wavPath = Join-Path $rt 'enroll_tmp.wav'
  Write-Host "接下来录 $Seconds 秒：请对着麦克风自然地说一段话（念段文字、说说今天干了啥都行），别只哼一声。"
  for ($i = 3; $i -ge 1; $i--) { Write-Host "  $i…"; Start-Sleep -Seconds 1 }
  Write-Host '  开始 —— 说话！'
  $raw = & python $voiceTrain enroll --seconds $Seconds --out $wavPath 2>&1 | Out-String
  $line = ($raw -split "`n" | Where-Object { $_.Trim() -ne '' } | Select-Object -Last 1)
  Write-Host ('  ' + $line.Trim())
  try { $j = $line | ConvertFrom-Json } catch { Write-Error "录音脚本输出看不懂：$raw"; exit 1 }
  if (-not $j.ok) { Write-Host ''; Write-Host '没听到声音（太小声或麦克风没开）。检查系统默认输入设备 / 麦克风权限，再重跑本脚本。' -ForegroundColor Yellow; exit 1 }
  $wavPath = $j.wav
} else {
  if (-not (Test-Path -LiteralPath $wavPath)) { Write-Error "找不到 wav：$wavPath"; exit 1 }
}
Need node '装 Node.js 18+'
Write-Host "登记声纹：$Name ← $wavPath"
& node $enrollJs add $Name $wavPath
if ($LASTEXITCODE -ne 0) { Write-Error 'enroll.js add 失败'; exit 1 }
& node $enrollJs list
if ($Wav -eq '' -and (Test-Path -LiteralPath $wavPath)) { Remove-Item -LiteralPath $wavPath -Force -ErrorAction SilentlyContinue }
Write-Host ''
Write-Host '好了！现在可以： powershell -ExecutionPolicy Bypass -File .\start-codive.ps1 起浮窗，然后点浮窗 / 打响指 / 说「CoDive」。'
Write-Host '想更稳：再跑一次本脚本（同名会覆盖模板）；嫌太宽松：在浮窗设置面板把「相似度门槛」调高（默认 0.42）。'
