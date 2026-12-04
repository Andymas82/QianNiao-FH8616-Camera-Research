# Hidden CLI commands and debugging

Tested device: QianNiao QN-L23PA0904 / FH8616, firmware 20250721.1640. Research date: 2026-12-04.

The firmware includes a local command client at /app/bin/cmd. Offline inspection of the unpacked apollo executable revealed a large command help table. The local abstract UNIX sockets @jap_server and @jdc_server were observed listening; their exact division of responsibilities remains unverified.

Use only on personally owned or authorized devices on a trusted LAN. An OK response indicates command acceptance, not necessarily that a feature is supported or operational. Do not execute unfamiliar setters during a live stream.

## Verified read-only commands

| Command (prefix with /app/bin/cmd) | Observed result |
|---|---|
| get_md_type | Current detector bitmask |
| human_get_thresh 0 / 1 / 2 | Runtime thresholds 31 / 41 / 20 |
| human_config | OK; configuration detail not returned in ordinary SSH output |
| db_list | Current configuration entries |
| get_dev_caps 1 | Empty JSON object |
| get_dev_config 1 | Device configuration |
| get_facext_config 1 | Encoder resolution and settings |
| db_get sound_detect | FAIL; key or group not resolved |

The active profile is PYNWN-01. /app/abin/app.cfg and board.cfg resolve through /usr/prodid_cur to the active product directory. Factory settings are not necessarily the running configuration.

## Live diagnostics

The embedded help defines log_enable [service] [0|1] and pts_start / pts_stop for a diagnostic monitor.

On the tested unit, pts_start returned "telnet monitor started." and created a zero-byte /tmp/dbg_telnet flag. No additional listening TCP port was observed. Live human detection traces subsequently appeared in the interactive SSH terminal after enabling human logging. The exact transport and output routing are not established.

The apollo stdout and stderr descriptors initially pointed to /dev/console. Kernel dmesg did not contain the human detector trace.

For an authorized isolated device, use a short diagnostic session:

```sh
/app/bin/cmd pts_start
/app/bin/cmd log_enable human 1
```

Disable after testing, preferably using a separate SSH connection if the first terminal is flooded:

```sh
/app/bin/cmd log_enable human 0
/app/bin/cmd pts_stop
```

A timed session using sleep and a cleanup command is a possible improvement, but noninteractive capture has not been validated. Do not restart apollo merely to retrieve logs. The flag /var/human_print was found in firmware strings but its semantics were not verified.

Discovered logging categories: discovery, onvif, soap_rx, soap_tx, http_rx, event, motion, motrk, human, osd, monitor, cloud, venc, rtsp, light, ae_debug, record, frm, ifrm. Only human logging was explicitly tested here.

SD logging paths /mnt/sd/sd_log_enable, /app/userdata/sd_log_enable and /mnt/sd/log/ were identified in the recording subsystem. They were not activated; general diagnostic redirection to SD remains unverified.

## AI and motion commands

| Command | Status / purpose |
|---|---|
| human_osd [1/2] | Accepted; human-following overlay observed |
| set_md_type [mask] | Tested masks 5 and 45; original 5 restored |
| vehicle_onoff [0/1] | Accepted; detection not demonstrated |
| human_get_thresh [id] | Verified |
| human_set_thresh [id] [threshold] | Discovered, not tested |
| human_onoff [0/1] | Discovered |
| face_onoff [0/1] | Discovered; face detection unverified |
| face_capture [0/1] | Discovered, not tested |
| human_area_type [0/1/2] | Discovered; meanings unresolved |
| human_interval [ms] | Discovered |
| human_mode [0/1] | Full-frame / ROI-only according to firmware help |
| get_track_mode | Discovered |
| set_track_mode [0/1/2] | Disabled / motion / human tracking according to help |
| md_sensitivity [threshold] [framedelay] | Discovered |
| get_md_sensitivity | Discovered |
| md_cells | Discovered |

See [AI detection research](ai-detection.md) for experimental evidence and limitations.

## Video, imaging and audio command inventory

The following syntax was extracted from embedded help strings. Unless specifically stated elsewhere in this repository, it is not a tested recipe.

| Command | Firmware-described purpose |
|---|---|
| set_osd [content] | Set OSD content |
| osd_start / osd_stop | Start / stop OSD |
| enable_osd_dbg [0/1] | OSD debugging |
| cap_yfrm [ch] [file] [type] | Capture Y or YUV frame (0/1) |
| cap_jpg [qp] [speed] [file] [width] [height] | JPEG capture |
| capture_video [0/1] [ch] | Stop / start capture |
| set_video_size [profile] [width] [height] | Set video size |
| set_fps [fps] | Set encoder frame rate |
| change_bitrate [ch] [kbps] | Change bitrate |
| set_venc [ch]_[width]_[height]_[bitrate] | Encoder configuration |
| get_video_ppt [ch] | Read video properties |
| set_video_gov [ch] [gov] | GOP configuration |
| request_idr [ch] [qp] | Request IDR frame |
| set_rmf [rotate] [mirror] [flip] | Rotate / mirror / flip |
| set_sharpness [mode] [value] | Sharpness, mode 0/1 and value 0–255 |
| isp_crop [x] [y] [w] [h] | ISP crop |
| get_antiflick | Read anti-flicker settings |
| get_daynight_mode | Read day/night mode |
| get_light_mode | Read light mode |
| audio_check [0/1/2] | Stop / start / get audio test results |
| qrcode_check [0/1/2] | Stop / start / get QR test results; deliberately untested |
| coolview [0/1] | Unknown feature; untested |

Commands that change video parameters can disrupt RTSP. Factory reset, firmware update, watchdog and device identity modification commands were also found, but were not exercised and are intentionally excluded from the operational examples.

## Security observation

The Wi-Fi driver emitted key material in kernel diagnostic output during connection setup. Raw logs, databases, private keys, credentials and proprietary firmware are not published. This observation does not establish remote exposure of the logged material.

## Research limits

This inventory is derived from embedded help and selected live tests, not a vendor-supported API specification. Universal firmware may contain commands for other hardware variants. No claim is made that every command works on the tested camera.
