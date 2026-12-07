# Beyond the $6 IP Camera

**QianNiao FH8616 — local control, embedded Linux and camera research**

![Platform](https://img.shields.io/badge/platform-FH8616-blue) ![RTSP](https://img.shields.io/badge/RTSP-tested-brightgreen) ![ONVIF](https://img.shields.io/badge/ONVIF-tested-brightgreen) ![SSH](https://img.shields.io/badge/SSH-demonstrated-brightgreen) ![License](https://img.shields.io/badge/license-MIT-blue)

What can a six-dollar Wi-Fi PTZ camera do beyond its companion mobile app?

This independent research project explores inexpensive QianNiao cameras using local networking, standard camera protocols and embedded Linux diagnostics. Two personally owned units were investigated in November–December 2026.

## Highlights

- **Offline AI voice control:** the camera recognizes spoken keywords using a local DS-CNN model ([pretrained quantized weights](https://github.com/ARM-software/ML-KWS-for-MCU/blob/master/Deployment/Source/NN/DS_CNN/ds_cnn_weights.h)) and moves its own PTZ motors. English was tested; the recognition language and vocabulary are determined by the model, not the camera hardware. See [voice control experiment](docs/voice-control.md) and [video demonstration](https://www.youtube.com/shorts/YaYvE3pxSgc).

- **Wi-Fi monitor mode advertised by the stock driver:** verified through a read-only nl80211 query; raw frame reception and concurrent streaming remain untested. See [monitor mode findings and privacy implications](docs/wifi.md#monitor-mode-capability-2026-12-07).
- **Wi-Fi 6 verified:** ESWIN ECR6600U USB radio, connected using 802.11ax on 2.4 GHz (2447 MHz, channel 8, 20 MHz); 5 GHz is not supported by the chipset. See [Wi-Fi hardware and capabilities](docs/wifi.md).
- Local RTSP video playback without relying on the companion app for playback.
- PTZ control from Windows PowerShell.
- ONVIF home-position experiments.
- Embedded Linux diagnostics and filesystem observations.
- Local speaker playback of custom AAC audio and PC-generated text-to-speech over SSH; see [audio playback](docs/audio-playback.md).
- Approximately 2 MP GC2375 sensor input (1600 × 1200) verified despite 720p video output; see [hardware findings](docs/hardware.md#sensor-input-versus-video-output-2026-12-04).
- Direct uncompressed 1280 × 720 NV12 frame capture from VPU channel 0, bypassing H.264; native JPEG capture limited to 640 × 368 in tested configurations. See [imaging pipeline and capture experiments](docs/hardware.md#imaging-pipeline-and-direct-frame-capture-2026-12-04).
- Local human-detection overlays, three embedded detection model files, runtime threshold queries and live AI diagnostics; see [AI research](docs/ai-detection.md).
- Hidden local CLI command inventory and diagnostic monitor; see [hidden commands](docs/hidden-commands.md).
- Identification and unpacking of UPX-packed ARM firmware executables.
- Successful local SSH public-key login to both research units running an owner-installed Dropbear build.
- Stable SSH server identity after restart on both units, without disabling host-key verification.
- Colour video observed after dark and after an initial power cycle on one test unit; forced DAY commands accepted on both units.
- Successful service startup on a nominal 256 MB FAT32 card; a card-free boot left local services unavailable.
- Original DOOM shareware running natively on the FH8616 via SSH terminal rendering; see [the DOOM experiment](docs/doom.md) and [video demonstration (YouTube Shorts)](https://www.youtube.com/shorts/MVJxiNtdoxY).

## Tested hardware

| Item | Observation |
|---|---|
| Camera | QianNiao QN-L23PA0904 |
| Hardware ID | QN-IPC-FH8616 |
| Firmware | 20250721.1640 |
| Companion app | V360 Pro |
| Processor | Fullhan FH8616 / ARMv6L |
| Wi-Fi chipset | ESWIN ECR6600U (USB, 2.4 GHz, 802.11b/g/n/ax) |
| Verified Wi-Fi connection | 802.11ax, channel 8, 20 MHz |
| Detected sensor input | 1600 × 1200 (1.92 MP) |
| Current ISP / RTSP output | 1280 × 720 (0.92 MP) |
| RTSP | TCP 8554 |
| ONVIF | TCP 6688 |
| Research SSH | TCP 2222, after local installation |

These observations are specific to the tested units. Similar-looking cameras may use different hardware or firmware.

## Quick start

For a camera you own, connected to a trusted local network:

1. Check the known network services with [Test-CameraPorts.ps1](scripts/powershell/Test-CameraPorts.ps1).
2. Prepare the FAT32 microSD application configuration and open the RTSP stream using [the configuration and playback guide](docs/rtsp.md).
3. Explore the standard control operations in [ONVIF PTZ](docs/onvif-ptz.md).
4. Read the [SSH research notes](docs/ssh.md) and [hardware findings](docs/hardware.md).

## Documentation

| Guide | Contents |
|---|---|
| [Hardware and firmware](docs/hardware.md) | Chipset, sensor, filesystem |
| [Firmware binary unpacking](docs/firmware-unpacking.md) | UPX-packed executables, commands and SHA-256 fingerprints |
| [Linux diagnostics](docs/linux-diagnostics.md) | Kernel, libraries, processes and imaging configuration |
| [Network services](docs/network-services.md) | Observed ports and service status |
| [Wi-Fi hardware and capabilities](docs/wifi.md) | ECR6600U, Linux driver, live Wi-Fi 6 diagnostics, monitor mode capability and 5 GHz limitation |
| [RTSP playback](docs/rtsp.md) | SD card app.cfg, local video access and VLC playback |
| [ONVIF PTZ](docs/onvif-ptz.md) | Movement, presets and imaging |
| [Day/night mode](docs/day-night-mode.md) | Forced DAY commands, illumination and persistence limits |
| [SSH research](docs/ssh.md) | Embedded Linux access milestone and limitations |
| [Built-in AI and object detection](docs/ai-detection.md) | Model files, thresholds, detector masks and experimental results |
| [Hidden CLI commands](docs/hidden-commands.md) | Local commands, live diagnostics and verification limits |
| [Local audio playback and text-to-speech](docs/audio-playback.md) | Built-in player, custom AAC, offline speech synthesis |
| [Offline AI voice control](docs/voice-control.md) | Local microphone, quantized DS-CNN, live keyword recognition and PTZ |
| [DOOM on a $6 camera](docs/doom.md) | ARMv6 cross-compilation, terminal gameplay and limitations |
| [Research timeline](docs/research-timeline.md) | Experimental history |
| [Security](SECURITY.md) | Safe handling of devices and research artifacts |

## Research status

| Feature | Status |
|---|---|
| RTSP playback | Demonstrated |
| Wi-Fi 6 (802.11ax) | Verified on one unit at 2447 MHz, 20 MHz |
| Wi-Fi monitor mode | Advertised via nl80211; raw frame reception not tested |
| Local custom audio and text-to-speech playback | Demonstrated |
| Native JPEG capture | Demonstrated at 640 × 368 |
| Uncompressed VPU frame capture | Demonstrated at 1280 × 720, NV12 |
| Native 1600 × 1200 image capture | Not demonstrated; resolution override not attempted |
| Local PTZ movement | Demonstrated |
| PTZ home preset | Reported working in earlier tests |
| SSH key login | Demonstrated after local installation |
| Reproducible SSH installation package | Pending source review |
| SSH persistence after reboot | Demonstrated on both units with SD installed |
| Local services without SD card | Unavailable in a card-free boot test |
| Image rotation persistence | Not verified |
| Colour imaging after dark | Demonstrated on one test unit, including an initial power cycle; commands accepted on both units, with low-light and persistence checks still open on the second |
| Local human detection and OSD | Human-following overlay observed; model-specific detection counts not yet captured |
| Embedded AI models and runtime thresholds | Three model files and threshold queries verified |
| Live AI diagnostics and motion coordinates | Demonstrated |
| Face, vehicle, sound detection | Discovered; operational detection not conclusively verified |
| QR scanning and people counting | Discovered, not tested |
| Offline AI voice control | Four recorded direction commands recognized in order; live voice-driven PTZ reported working |
| DOOM-ASCII on camera | First-level rendering demonstrated; concurrent livestream reported |

## Reproducibility limits

RTSP and the offline UPX workflow are documented with concrete examples. The original Windows PTZ command transcript, exact SD-based SSH installation procedure and original executable extraction record are still missing. This is a research record, not yet a complete factory-to-SSH tutorial.

## Real-world application

This research was motivated by the possibilities of low-cost cameras for interactive live experiences.

Explore one application at **[XmasMess.com](https://xmasmess.com)**.

This repository is standalone and does not contain the application's private implementation.

### Practical examples

- **PS5 DualSense PTZ control:** a Bluetooth-connected controller on Windows 11 drives the camera via Python and local ONVIF, with analog-stick movement, D-pad control and terminal command feedback. See [gamepad control notes](docs/onvif-ptz.md#ps5-dualsense-control) and [video demonstration](https://www.youtube.com/shorts/nM0s6umCE78).
- **Offline voice control:** [native on-camera keyword recognition and PTZ control](docs/voice-control.md).

## Responsible research

Use these materials only with devices you own or have permission to investigate. Keep camera services on a trusted LAN. Do not publish private keys, credentials, device configuration databases or proprietary firmware. See [SECURITY.md](SECURITY.md).

## License

MIT for original repository documentation and scripts. Third-party firmware and binaries are not included or relicensed.
