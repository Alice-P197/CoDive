<#
  start-codive.ps1 — 启动 CoDive 浮窗（Codex 插件 · 自包含）
  用插件自带的 vendor\electron\electron.exe 拉起 app；不依赖 ayla 或 scripts。
#>
param([string]$PluginRoot = $PSScriptRoot)
$ErrorActionPreference = 'Stop'
$app = Join-Path $PluginRoot 'app'
$exe = Join-Path $PluginRoot 'vendor\electron\electron.exe'
if (-not (Test-Path -LiteralPath (Join-Path $app 'main.js'))) { Write-Error "找不到 app\main.js：$app"; exit 1 }
if (-not (Test-Path -LiteralPath $exe)) { Write-Error "找不到内置 electron：$exe"; exit 1 }
Start-Process -FilePath $exe -ArgumentList ('"' + $app + '"') -WorkingDirectory $app -WindowStyle Hidden
Write-Host "CoDive 已启动：$exe"