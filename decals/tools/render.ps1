# Runs shot.mjs in the background (tool calls have a short timeout) and waits until it is done.
# Usage: powershell -File render.ps1 <folder> <json> <prefix> <#body>
param([string]$Dir, [string]$Json, [string]$Prefix, [string]$Body)
$shot = Join-Path $PSScriptRoot 'shot.mjs'
Remove-Item -ErrorAction SilentlyContinue (Join-Path $Dir "$Prefix.done")
$cmd = "node `"$shot`" `"$Json`" `"$Prefix`" `"$Body`" > `"$Prefix.log`" 2>&1 & echo done > `"$Prefix.done`""
Start-Process -FilePath cmd.exe -ArgumentList '/c', $cmd -WorkingDirectory $Dir -WindowStyle Hidden
