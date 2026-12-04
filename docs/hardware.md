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

## Filesystem observations

- `/app` — application directory.
- `/app/abin/gc2375_mipi_ipc_def.db` — identified factory configuration database path.
- `/app/userdata/ipc.db` — observed user configuration database (5,361 bytes in one sample).

Raw databases, firmware and device-specific configuration are not redistributed. The database schema and safe modification procedure are not yet documented.
