param([switch]$Elevated)

if (-not $Elevated) {
    Start-Process powershell -Verb RunAs -ArgumentList "-ExecutionPolicy Bypass -NoProfile -File `"$PSCommandPath`" -Elevated"
    exit
}

$ErrorActionPreference = "Continue"
$myIniPath = "C:\ProgramData\MySQL\MySQL Server 8.0\my.ini"
$oldDataDir = "C:\ProgramData\MySQL\MySQL Server 8.0\Data"
$newDataDir = "D:\E-LEARNING CONTENT MANAGEMENT SYSTEM WITH QUIZ MODULES\mysql-data"

Write-Host "Stopping MySQL80 service..."
Stop-Service -Name MySQL80 -Force

Write-Host "Copying data files from $oldDataDir to $newDataDir..."
# Changed from /COPYALL to /COPY:DATSO to avoid 'Manage Auditing' user right issues
robocopy "$oldDataDir" "$newDataDir" /E /COPY:DATSO
if ($LASTEXITCODE -ge 8) {
    Write-Host "Error copying files. (Robocopy Exit Code: $LASTEXITCODE)"
    Start-Sleep -Seconds 10
    exit 1
}

Write-Host "Updating my.ini..."
(Get-Content $myIniPath) -replace '(?i)^datadir=.*', "datadir=""D:/E-LEARNING CONTENT MANAGEMENT SYSTEM WITH QUIZ MODULES/mysql-data""" | Set-Content $myIniPath

$logDir = "D:/E-LEARNING CONTENT MANAGEMENT SYSTEM WITH QUIZ MODULES/logs/mysql"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null

(Get-Content $myIniPath) -replace '(?i)^log-error=.*', "log-error=""$logDir/error.log""" | Set-Content $myIniPath
(Get-Content $myIniPath) -replace '(?i)^slow_query_log_file=.*', "slow_query_log_file=""$logDir/slow_query.log""" | Set-Content $myIniPath
(Get-Content $myIniPath) -replace '(?i)^general_log_file=.*', "general_log_file=""$logDir/general.log""" | Set-Content $myIniPath

Write-Host "Starting MySQL80 service..."
Start-Service -Name MySQL80

Write-Host "MySQL configuration completed successfully!"
Start-Sleep -Seconds 5
