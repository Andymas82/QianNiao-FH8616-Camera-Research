# Hardware and firmware

| Item | Observed value |
|---|---|
| Camera | QianNiao QN-L23PA0904 |
| Hardware ID | QN-IPC-FH8616 |
| Firmware | 20250721.1640 |
| Companion app | V360 Pro |
| SoC | Fullhan FH8616, ARMv6L |
| Sensor | GC2375 MIPI (reported in diagnostics) |
| Detected sensor input (CAM2) | 1600 × 1200 (1.92 MP) |
| ISP output | 1280 × 720 |
| Frame rate | Approximately 10.02 FPS at night, 15.25 FPS in daylight |
| Shell | BusyBox ash |
| SD mount | `/mnt/sd` |

These are observations from two personally owned test units, not a guarantee of compatibility across all similarly branded cameras. The ISP error counter was zero during the recorded diagnostic sample.

## Sensor input versus video output (2026-12-04)

A read-only diagnostic on CAM2 (`cat /proc/driver/isp`) revealed:

```text
Sensor FPS:             10000/499(20.00)
ISP Resolution:         1280x720
Detect frame size:      2004x1870
Detect input size:      1600x1200
VI OVERFLOW Count:      0
```

A single PNG frame captured from RTSP with FFmpeg independently confirmed H.264 video at 1280 × 720, 15 FPS.

The detected sensor input contains 1.92 million pixels (approximately 2 MP), whereas the current ISP and RTSP output contains 0.92 million pixels (approximately 1 MP). This is evidence of a higher-resolution sensor input than the delivered video, not proof that full-resolution JPEG capture or streaming is supported. Whether the ISP output can be increased remains unverified. The frame-size diagnostic field is not treated as active image resolution.

## Imaging pipeline and direct frame capture (2026-12-04)

The active sensor configuration on CAM2 was confirmed through the `libsensor.so`, `sensor.bin` and `ipc_def.db` symlinks, all selecting GC2375 MIPI. The existing `/app/userdata/sensor.inf` contains:

```ini
sensor=gc2375_mipi
sensor_height=720
sensor_width=1280
```

Read-only diagnostics (`/proc/driver/isp`, `/proc/driver/vpu`, `/proc/driver/media_process`) established the active pipeline:

```text
Detected sensor input: 1600x1200
ISP output / VPU input: 1280x720
  VPU_CHN0 -> H264_CHN0  [1280x720]
  VPU_CHN1 -> H264_CHN1  [640x368]
           -> JPEG
  VPU_CHN2: NOT CREATED
```

### Native JPEG capture

The unpacked Apollo executable contains the following CLI usage strings:

```text
snapshot <output jpg file> [idx]
cap_jpg <qp> <speed> <jpg file> <width> <height>
cap_yfrm <ch> <file> <type: 0 only y data; 1 yuv data,default 0>
```

The existing application configuration contains `snapshotcapture=yes`. On CAM2 the following commands returned OK:

```sh
/app/bin/cmd snapshot /tmp/snap0.jpg 0
/app/bin/cmd snapshot /tmp/snap1.jpg 1
/app/bin/cmd snapshot /tmp/snap2.jpg 2
/app/bin/cmd cap_jpg 90 1 /tmp/fullres.jpg 1600 1200
```

All four JPEG files were verified with FFprobe as **640 × 368**, including the explicit 1600 × 1200 request. The latter file was 32,853 bytes. JPEG driver counters increased, with zero dropped frames in the recorded sample. The media-process diagnostic confirmed JPEG was bound to VPU channel 1. The meanings and valid ranges of the quality/speed arguments were not fully established.

### Uncompressed 720p frame capture

The following command successfully captured a frame from VPU channel 0 before H.264 encoding:

```sh
/app/bin/cmd cap_yfrm 0 /tmp/frame0.yuv 1
ls -l /tmp/frame0.yuv
```

The resulting file was exactly 1,382,400 bytes (1280 × 720 × 1.5). The frame was downloaded over SSH using binary-safe redirection in Windows cmd.exe (the camera has no SCP executable). On the PC, FFmpeg produced a correctly coloured PNG using NV12:

```powershell
ffmpeg -hide_banner -f rawvideo -pixel_format nv12 -video_size 1280x720 -i frame0.yuv -frames:v 1 -update 1 -y raw_frame.png
```

Interpreting the same bytes as planar yuv420p produced incorrect colours and visible chroma artifacts. NV12 produced a visually correct colour image. The timestamp overlay was already present in the captured frame; this is processed ISP/VPU output, not raw Bayer sensor data.

| Capture method | Verified output |
|---|---|
| RTSP/H.264 | 1280 × 720 |
| Native snapshot, indices 0–2 | 640 × 368 JPEG |
| cap_jpg with 1600 × 1200 request | 640 × 368 JPEG |
| cap_yfrm channel 0 | 1280 × 720 uncompressed NV12 |
| Full sensor-resolution capture | Not demonstrated |

### Hardware resources and stopping point

`/proc/driver/chip` reported FH8616, 512 Mbit DDR (64 MiB), platform ID 0x18112301 and package ID 0x38605. The Linux memory report showed 40,988 KiB total. The dedicated VMM pool reported 18.500 MiB total, 13.222 MiB used and 5.277 MiB free. VPU channel 0 used 4,200 KiB and channel 1 used 1,084 KiB. Increasing the imaging resolution would require additional video buffers and may exceed hardware or firmware limits.

The firmware partition is read-only SquashFS; userdata is writable JFFS2. Although the sensor configuration is writable, no resolution override, ISP reinitialization or reboot experiment was performed. The configuration database has a DCRC header and was not decoded or modified. Research stopped here to preserve the working camera and live-stream setup. The observed 2 MP sensor input does not establish that the FH8616 can deliver a native 2 MP image. The verified maximum captured image remains 1280 × 720.

## Filesystem observations

- `/app` — application directory.
- `/app/abin/gc2375_mipi_ipc_def.db` — identified factory configuration database path.
- `/app/userdata/ipc.db` — observed user configuration database (5,361 bytes in one sample).

Raw databases, firmware and device-specific configuration are not redistributed. The database schema and safe modification procedure are not yet documented.
