# ONVIF PTZ and imaging

Local PTZ control from Windows PowerShell and Android Termux was demonstrated. The tested ONVIF port was 6688. Discover service addresses and media profile tokens with an ONVIF client instead of assuming identical paths across firmware releases.

## Movement

Use ONVIF `ContinuousMove` followed by `Stop`, or a supported relative movement operation. Verify axis direction and velocity range on your own unit; mounting orientation can change perceived movement.

## Home position

Earlier PTZ experiments reported successful `SetPreset` and `GotoPreset` with token `Preset1`. `GetStatus` did not expose a usable position in that workflow. Later capability observations indicated unsupported presets in some contexts; PTZ presets and imaging presets are different features. Cold-boot persistence and support across firmware revisions remain unverified.

## Imaging

Imaging capabilities and IR-cut settings were investigated. Image orientation persistence, impact on movement axes and manual night-mode switching remain open. No universal flip command is claimed.
