# Local network services

| Service | TCP port | Result |
|---|---:|---|
| RTSP | 8554 | Playback confirmed |
| ONVIF | 6688 | Local control confirmed |
| SSH | 2222 | Confirmed after owner-installed Dropbear, not a factory service |
| HTTP | 80 | Closed in earlier tests |

On 1 December 2026, RTSP, ONVIF and SSH were all reachable on the second test camera. Use a trusted isolated LAN. Do not expose these services to the Internet. Device addresses and credentials are intentionally omitted.

Run the [PowerShell service check](../scripts/powershell/Test-CameraPorts.ps1) against your own camera after replacing the example address.
