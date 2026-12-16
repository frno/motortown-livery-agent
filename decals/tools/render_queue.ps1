# Runs several shot.mjs renders one after another in the background (never two at the same time).
# Usage: powershell -File render_queue.ps1 <folder> <#body> <json1>:<prefix1> <json2>:<prefix2> ...
# Writes <prefix>.log per render and queue.done when all are finished.
param([string]$Dir, [string]$Body, [Parameter(ValueFromRemainingArguments = $true)][string[]]$Jobs)
$shot = Join-Path $PSScriptRoot 'shot.mjs'
Remove-Item -ErrorAction SilentlyContinue (Join-Path $Dir 'queue.done')
$parts = foreach ($j in $Jobs) {
    $json, $prefix = $j -split ':', 2
    "node `"$shot`" `"$json`" `"$prefix`" `"$Body`" > `"$prefix.log`" 2>&1"
}
$cmd = ($parts -join ' & ') + ' & echo done > queue.done'
Start-Process -FilePath cmd.exe -ArgumentList '/c', $cmd -WorkingDirectory $Dir -WindowStyle Hidden
