# Embedded Linux diagnostic findings

Source: camera diagnostic transcript collected on 1 December 2026. This is a selected, sanitized record, not a complete firmware dump.

## Platform

- Linux 4.9.129, kernel build dated 2024-11-11 15:15:49.
- Kernel build compiler: GCC 6.5.0 (arm_multilib_uclibc_20200924).
- Machine: FH8616; uname reports armv6l.
- CPU part 0xb76, revision 7; VFP, Thumb and EDSP reported.
- BusyBox 1.26.2 reported by the earlier diagnostic.
- SDHC card: approximately 7.42 GiB, FAT32, mounted at /mnt/sd.

## Application and libraries

The diagnostic process list included apollo, /app/abin/dev_ctrl, wpa_supplicant, inetd and udhcpc. The principal application libraries are under /app/lib; /usr/lib was absent.

Sensor libraries observed: libgc030a_mipi.so, libgc1034_mipi.so, libgc1054_mipi.so, libgc1084_mipi.so, libgc2023_mipi.so, libgc2033_mipi.so, libgc2053_mipi.so and libgc2375_mipi.so. The existence of a library does not establish that its corresponding sensor is installed.

## Imaging configuration observations

The diagnostic snapshot reported these configuration values:

| Setting | Value |
|---|---|
| smart_ir | yes |
| ldr_region | [0,900,day],[600,-1,night] |
| nightday_latency | 3000 |
| ircut_twice | 1 |
| ptz_type | pwm |
| pan_invert | 1 |
| venc_capa | h264 |
| rtsp_audio | yes |
| ipc_audio | yes |

These are observed configuration values, not recommended changes. The sampled application configuration contained onvif=no and rtsp=auto even though local ONVIF and RTSP were observed in a separate network snapshot. Configuration defaults must not be equated with effective runtime state.

## Diagnostics from an existing authorized shell

Run the following read-only commands to inspect your own unit:

```sh
uname -a
cat /proc/cpuinfo
free
df -h
ls -l /app/lib
ls -l /proc/driver
cat /proc/driver/isp
cat /proc/driver/sadc
ps
```

The original SD diagnostic completed successfully. Its log also confirmed the factory database path recorded in the hardware guide. Device identifiers, addresses, full configuration databases and proprietary binaries are intentionally omitted.

## Limitations

Manual night-mode control and image-flip persistence are not established. The exact original SSH installer and extraction workflow are not available in the recovered transcript. No claim is made that the factory-to-SSH process can yet be reproduced from this repository alone.
