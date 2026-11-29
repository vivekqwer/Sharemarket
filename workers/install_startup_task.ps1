# Registers a Windows Scheduled Task that starts the worker supervisor when you log on (no admin rights needed).
# Runs hidden (pythonw), keeps running on battery, restarts on failure.
# Remove it any time with:  Unregister-ScheduledTask -TaskName "TradeSignalWorkers" -Confirm:$false
$root   = Split-Path -Parent $PSScriptRoot
$python = Join-Path $root ".venv\Scripts\pythonw.exe"
$script = Join-Path $root "workers\supervisor.py"

$action   = New-ScheduledTaskAction -Execute $python -Argument "`"$script`"" -WorkingDirectory $root
$trigger  = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
            -ExecutionTimeLimit ([TimeSpan]::Zero) -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 5) `
            -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName "TradeSignalWorkers" -Action $action -Trigger $trigger -Settings $settings `
    -Description "Sharemarket project: data, YouTube learning and research workers" -Force | Out-Null
Get-ScheduledTask -TaskName "TradeSignalWorkers" | Select-Object TaskName, State
