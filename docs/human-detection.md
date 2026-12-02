# Human detection over RTSP

Verified on CAM2 on 2026-12-02: QianNiao QN-L23PA0904, FH8616, firmware 20250721.1640. The camera drew a bounding box around a person in VLC, and the box followed the person moving in the frame. No external computer vision software or V360 Pro app was used for this test.

## Reproduction

With the existing SD-based local RTSP and SSH setup, back up `/mnt/sd/.appcfg/QN-L23PA0904/app.cfg` and add or update these entries (avoid duplicate keys):

```ini
human_detect=yes
human_osd=yes
```

Reboot. In this experiment the configuration alone did not produce visible boxes. The following runtime commands were subsequently accepted:

```sh
/app/bin/cmd human_mode 0
/app/bin/cmd human_onoff 1
/app/bin/cmd human_osd 1
```

`human_osd 2` was also accepted during the experiment; calling `human_osd` without an argument returned `FAIL`. The exact meaning of OSD types 1 and 2, the minimum required command sequence, and persistence across reboot remain unverified. View the existing RTSP stream in VLC and move in front of the camera.

## Firmware evidence

Three distinct 196.1 KiB model files were found in `/app/hdt_model/`: `model_human_77403532.bin`, `model_human_86185422.bin`, `model_human_86185770.bin`. Extracted printable strings from the unpacked `apollo` executable include `HDT_Init`, `HDT_LoadModel`, `HDT_Detect`, `HDT_Register_EventCB`, `hdt_get_frame`, `HDT_EVENT_HUMAN`, and a detection diagnostic with x/y/w/h and confidence fields.

Other command names and help strings found in the executable:

| Command | Firmware help / observed behavior |
| --- | --- |
| `human_config` | Configuration query; returned OK without details over SSH |
| `human_onoff 0/1` | Disable/enable human detection |
| `human_mode 0/1` | Full frame / ROI only |
| `human_osd 1/2` | Both accepted; exact semantics unknown |
| `human_interval` | Interval in milliseconds |
| `human_get_thresh` / `human_set_thresh` | Model ID and threshold controls |
| `get_track_mode` / `set_track_mode` | 0 disabled, 1 motion tracking, 2 human tracking |
| `face_onoff` / `vehicle_onoff` | Found in strings; not tested |

## Limits and next research

Cloud settings were disabled in the SD configuration (`cloud_enable=no`, `cloud_qn=no`, `cloud_zn=no`), but WAN isolation has not yet been tested. Firmware evidence and visible RTSP boxes strongly support on-device detection; fully offline operation is not independently verified. BGM counters were zero before the successful visual test; the exact inference hardware and pipeline remain unknown. Physical PTZ tracking is distinct from a moving bounding box and has not been tested. ONVIF human-specific event delivery, face/vehicle detection and multi-person behavior are not verified. No claim is made about face recognition or identity matching.
