# Hardware and firmware

| Item | Observed value |
|---|---|
| Camera | QianNiao QN-L23PA0904 |
| Hardware ID | QN-IPC-FH8616 |
| Firmware | 20250721.1640 |
| Companion app | V360 Pro |
| SoC | Fullhan FH8616, ARMv6L |
| Sensor | GC2375 MIPI (reported in diagnostics) |
| ISP output | 1280 × 720 |
| Frame rate | Approximately 10.02 FPS at night, 15.25 FPS in daylight |
| Shell | BusyBox ash |
| SD mount | `/mnt/sd` |

These are observations from two personally owned test units, not a guarantee of compatibility across all similarly branded cameras. The ISP error counter was zero during the recorded diagnostic sample.

## Filesystem observations

- `/app` — application directory.
- `/app/abin/gc2375_mipi_ipc_def.db` — identified factory configuration database path.
- `/app/userdata/ipc.db` — observed user configuration database (5,361 bytes in one sample).

Raw databases, firmware and device-specific configuration are not redistributed. The database schema and safe modification procedure are not yet documented.
