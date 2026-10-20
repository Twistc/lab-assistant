param(
    [int]$Port = 9890,
    [switch]$CheckOnly
)

$ErrorActionPreference = 'Stop'
$labRoot = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$labListener = @(Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue)
if ($labListener.Count -eq 0) {
    Write-Output "No local Lab Assistant is listening on port $Port."
    exit 0
}

# CommandLine may contain only '.venv\Scripts\python.exe app.py'. Resolve the
# actual HTTP server through its port, then verify its workspace and process.
$labStatus = Invoke-RestMethod -Uri "http://127.0.0.1:$Port/api/system_status" -TimeoutSec 5
if (-not $labStatus.root_dir -or (Resolve-Path -LiteralPath $labStatus.root_dir).Path -ne $labRoot) {
    throw "Port $Port belongs to another workspace; no process was stopped."
}
$labServerPid = [int]$labStatus.pid
if ($labServerPid -le 0 -or $labServerPid -notin $labListener.OwningProcess) {
    throw 'HTTP server PID does not match the listening process; no process was stopped.'
}
$labProcess = Get-CimInstance Win32_Process -Filter "ProcessId=$labServerPid"
if (-not $labProcess -or $labProcess.Name -notmatch '^python(w)?\.exe$' -or
    $labProcess.CommandLine -notmatch '(?:^|[\s"\\/])(?:app|server)\.py(?:[\s"]|$)') {
    throw 'The listening process is not a recognized Lab Assistant server.'
}
if ($CheckOnly) {
    Write-Output "Verified local Lab Assistant PID $labServerPid on port $Port in $labRoot"
    exit 0
}

$labTopics = Invoke-RestMethod -Uri "http://127.0.0.1:$Port/api/topics" -TimeoutSec 5
$labBusy = @($labTopics.topics | Where-Object {
    $_.working_status -and $_.working_status -notin @('idle', 'done', 'failed', 'cancelled', 'partial', 'interrupted')
})
if ($labBusy.Count -gt 0) {
    throw 'Lab Assistant has active tasks. Finish or cancel them before restarting.'
}
Stop-Process -Id $labServerPid -ErrorAction Stop
Wait-Process -Id $labServerPid -Timeout 10 -ErrorAction SilentlyContinue
if (Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue) {
    throw "Port $Port is still in use; restart was not completed."
}
Write-Output "Stopped local Lab Assistant PID $labServerPid on port $Port."
