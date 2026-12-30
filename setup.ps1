<#
  setup.ps1 — CoDive：一键装依赖（Windows 10/11 x64）
  做：检查 Python / Node → pip 装 Python 包 → 自检/补齐自带资源（vendor）→ 生成空声纹库骨架。
  用法：
    powershell -ExecutionPolicy Bypass -File .\setup.ps1
    powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipPip
#>
param([switch]$SkipPip)
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$tool = Join-Path $root 'tools\voice-call'
$vendor = Join-Path $root 'vendor'
$REL_URL = 'https://github.com/Alice-P197/CoDive/releases/download/v1.0.0/CoDive-1.0.0-win64.zip'
function Need($name, $hint) { if (-not (Get-Command $name -ErrorAction SilentlyContinue)) { Write-Error "缺少 $name。$hint"; exit 1 } }
Need python '请装 Python 3.10+ 并勾选 Add to PATH：https://www.python.org/downloads/'
Need node   '请装 Node.js 18+：https://nodejs.org/'

Write-Host '== 1/4 Python 包 =='
if ($SkipPip) { Write-Host '  跳过（-SkipPip）' } else {
  python -m pip install --user --disable-pip-version-check edge-tts sounddevice numpy scipy mss pillow opencv-python pyautogui pyperclip pygetwindow pywin32
  if ($LASTEXITCODE -ne 0) { Write-Error 'pip 安装失败'; exit 1 }
}

$need = @(
  'vendor\electron\electron.exe',
  'vendor\node_modules\sherpa-onnx-node\package.json',
  'vendor\node_modules\sherpa-onnx-win-x64\package.json',
  'vendor\models\sensevoice\sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17\model.int8.onnx',
  'vendor\models\sensevoice\sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17\tokens.txt',
  'vendor\models\speaker\3dspeaker_eres2net_base_sv_zh-cn_3dspeaker_16k.onnx',
  'tools\voice-call\ear.py', 'tools\voice-call\judge_daemon.js', 'tools\voice-call\say.py', 'tools\voice-call\enroll.js'
)
function Missing() { @($need | Where-Object { -not (Test-Path -LiteralPath (Join-Path $root $_)) }) }

Write-Host '== 2/4 自带资源（vendor：Electron + sherpa-onnx + 模型）=='
if ((Missing).Count -gt 0) {
  Write-Host "  本机还没有 vendor，从 GitHub Release 下载完整资源包（约 400 MB）：$REL_URL"
  $zip = Join-Path $env:TEMP 'CoDive-1.0.0-win64.zip'
  $curl = Get-Command curl.exe -ErrorAction SilentlyContinue
  if ($curl) { & curl.exe -fL --retry 3 -o $zip $REL_URL } else { Invoke-WebRequest -Uri $REL_URL -OutFile $zip }
  if (-not (Test-Path -LiteralPath $zip)) { Write-Error "下载失败：$REL_URL"; exit 1 }
  $tmp = Join-Path $env:TEMP ('codive_unpack_' + [guid]::NewGuid().ToString('N').Substring(0, 6))
  Expand-Archive -LiteralPath $zip -DestinationPath $tmp -Force
  if (-not (Test-Path -LiteralPath (Join-Path $tmp 'vendor\electron\electron.exe'))) { Write-Error '资源包里没有 vendor\electron（下载不完整？）'; exit 1 }
  robocopy (Join-Path $tmp 'vendor') $vendor /E /NFL /NDL /NJH /NJS /NP | Out-Null
  Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
  Remove-Item -LiteralPath $zip -Force -ErrorAction SilentlyContinue
} else { Write-Host '  vendor 已在本机' }

Write-Host '== 3/4 自检 =='
$m = Missing
if ($m.Count -gt 0) { Write-Error ('缺少自带文件：' + ($m -join ', ')); exit 1 }
Write-Host '  OK：Electron、sherpa-onnx、模型、引擎都在'

Write-Host '== 4/4 声纹库 =='
$vp = Join-Path $tool 'data\voiceprints.json'
if (-not (Test-Path -LiteralPath $vp)) {
  New-Item -ItemType Directory -Force -Path (Split-Path $vp) | Out-Null
  [IO.File]::WriteAllText($vp, '{"threshold":0.42,"speakers":[]}', (New-Object System.Text.UTF8Encoding($false)))
  Write-Host '  已生成空声纹库（还没登记任何人）'
} else { Write-Host '  声纹库已存在，保留不动' }

Write-Host ''
Write-Host '依赖就绪。下一步：'
Write-Host '  1) 录声纹（第一次必做）： powershell -ExecutionPolicy Bypass -File .\enroll-voice.ps1 -Name 我'
Write-Host '  2) 起浮窗：                 powershell -ExecutionPolicy Bypass -File .\start-codive.ps1'
Write-Host '  3) 在 Codex 对话里说「打电话」。'
