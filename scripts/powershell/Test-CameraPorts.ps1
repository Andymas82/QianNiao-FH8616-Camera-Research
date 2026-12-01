# Test known services on a camera you own.
param([Parameter(Mandatory=$true)][string]$CameraHost)
foreach ($port in @(8554,6688,2222)) {
    [pscustomobject]@{
        Host = $CameraHost
        Port = $port
        Reachable = (Test-NetConnection -ComputerName $CameraHost -Port $port -InformationLevel Quiet -WarningAction SilentlyContinue)
    }
}
