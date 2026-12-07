# ONVIF PTZ and imaging

Local PTZ control from Windows PowerShell and Android Termux was demonstrated. The tested ONVIF port was 6688. Discover service addresses and media profile tokens with an ONVIF client instead of assuming identical paths across firmware releases.

## Local control without SSH

PTZ uses the camera's built-in ONVIF service. Root access and an installed SSH server are not required. Enable ONVIF using the [SD card configuration](rtsp.md), then connect from a trusted local network.

Observed parameters on the tested firmware:

| Parameter | Value |
|---|---|
| PTZ endpoint | `http://YOUR-CAM-IP:6688/onvif/ptz_service` |
| Media profile token | `PROFILE_000` |
| Authentication | HTTP Digest |
| Message format | SOAP/XML |

## Windows PowerShell example

The [Control-CameraPTZ.ps1](../scripts/powershell/Control-CameraPTZ.ps1) script reconstructs the previously demonstrated movement workflow. The standalone script has not yet been re-tested against the physical camera. Run from the repository root in Windows PowerShell, replacing the example IP with your camera address.

```powershell
$cred = Get-Credential
.\scripts\powershell\Control-CameraPTZ.ps1 -CameraIP 192.168.1.100 -Direction Left -Credential $cred
.\scripts\powershell\Control-CameraPTZ.ps1 -CameraIP 192.168.1.100 -Direction Right -Credential $cred
.\scripts\powershell\Control-CameraPTZ.ps1 -CameraIP 192.168.1.100 -Direction Up -Credential $cred
.\scripts\powershell\Control-CameraPTZ.ps1 -CameraIP 192.168.1.100 -Direction Down -Credential $cred
.\scripts\powershell\Control-CameraPTZ.ps1 -CameraIP 192.168.1.100 -Direction Stop -Credential $cred
```

The script sends `ContinuousMove` with a one-second requested timeout and attempts `Stop` in a `finally` block. Default speed is 0.25 and default movement duration is 500 ms. Verify direction and stop behavior before extended use. Credentials are supplied interactively; no camera password is embedded in the script.

## Movement

Use ONVIF `ContinuousMove` followed by `Stop`, or a supported relative movement operation. Verify axis direction and velocity range on your own unit; mounting orientation can change perceived movement.

## Home position

Earlier PTZ experiments reported successful `SetPreset` and `GotoPreset` with token `Preset1`. `GetStatus` did not expose a usable position in that workflow. Later capability observations indicated unsupported presets in some contexts; PTZ presets and imaging presets are different features. Cold-boot persistence and support across firmware revisions remain unverified.

## Imaging

Imaging capabilities and IR-cut settings were investigated. Image orientation persistence, impact on movement axes and manual night-mode switching remain open. No universal flip command is claimed.

## PS5 DualSense control

[Video demonstration (YouTube Shorts)](https://www.youtube.com/shorts/nM0s6umCE78)

On 2026-12-07, a Bluetooth-connected PS5 DualSense controller was used on Windows 11 to move a personally owned camera through its existing ONVIF PTZ service. The Python prototype uses pygame-ce and requests; no SSH or firmware changes are required.

The prototype maps the left stick and D-pad to PTZ movement, requests Stop when released, and displays commands in the terminal. Triangle and Cross were assigned to SetHomePosition and GotoHomePosition respectively; successful storage and recall using those buttons have not been independently confirmed. This is a practical application of existing ONVIF support rather than a new firmware capability.

### Running the example

Download [dualsense_camera.py](../scripts/python/dualsense_camera.py), pair the controller with Windows over Bluetooth, and install the dependencies:

```powershell
python -m pip install pygame-ce requests
python dualsense_camera.py --host YOUR-CAM-IP --username YOUR-USERNAME
```

Enter the camera password when prompted. The default ONVIF port is 6688 and profile is PROFILE_000; override with `--port` and `--profile` if needed. The PTZ service path is specific to the tested firmware. Triangle overwrites the camera's existing HOME position if supported. Verify button mapping, direction and stopping behavior before extended use. The published parameterized version has not been re-tested against the physical camera. Use only on authorized devices on a trusted LAN.
