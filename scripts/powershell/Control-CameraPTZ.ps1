# Local ONVIF PTZ control for an owned camera.
# Reconstructed example; not yet re-tested as a standalone script.
param(
    [Parameter(Mandatory=$true)]
    [string]$CameraIP,
    [int]$Port = 6688,
    [string]$ProfileToken = "PROFILE_000",
    [ValidateSet("Left","Right","Up","Down","Stop")]
    [string]$Direction = "Stop",
    [ValidateRange(0.01,1.0)]
    [double]$Speed = 0.25,
    [ValidateRange(50,900)]
    [int]$DurationMs = 500,
    [pscredential]$Credential = (Get-Credential)
)
$ErrorActionPreference = "Stop"
$uri = "http://$($CameraIP):$Port/onvif/ptz_service"
$token = [System.Security.SecurityElement]::Escape($ProfileToken)

function Send-Ptz([string]$Body) {
    $xml = @"
<s:Envelope xmlns:s="http://www.w3.org/2003/05/soap-envelope" xmlns:tptz="http://www.onvif.org/ver20/ptz/wsdl" xmlns:tt="http://www.onvif.org/ver10/schema">
<s:Body>$Body</s:Body>
</s:Envelope>
"@
    Invoke-WebRequest -Uri $uri -Method POST -Credential $Credential -ContentType "application/soap+xml; charset=utf-8" -Body $xml -UseBasicParsing -TimeoutSec 5 | Out-Null
}

function Stop-Camera {
    Send-Ptz "<tptz:Stop><tptz:ProfileToken>$token</tptz:ProfileToken><tptz:PanTilt>true</tptz:PanTilt></tptz:Stop>"
}

if ($Direction -eq "Stop") {
    Stop-Camera
    return
}

$x = 0.0
$y = 0.0
switch ($Direction) {
    "Left"  { $x = -$Speed }
    "Right" { $x = $Speed }
    "Up"    { $y = $Speed }
    "Down"  { $y = -$Speed }
}
$xs = $x.ToString([cultureinfo]::InvariantCulture)
$ys = $y.ToString([cultureinfo]::InvariantCulture)
$body = @"
<tptz:ContinuousMove>
<tptz:ProfileToken>$token</tptz:ProfileToken>
<tptz:Velocity><tt:PanTilt x="$xs" y="$ys"/></tptz:Velocity>
<tptz:Timeout>PT1S</tptz:Timeout>
</tptz:ContinuousMove>
"@
try {
    Send-Ptz $body
    Start-Sleep -Milliseconds $DurationMs
}
finally {
    Stop-Camera
}
