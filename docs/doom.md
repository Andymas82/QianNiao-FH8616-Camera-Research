# Running DOOM on a $6 IP camera

**Experiment date: 4 December 2026 — CAM2**

The original DOOM shareware game was successfully launched on the camera itself using [DOOM-ASCII](https://github.com/wojciech-graj/doom-ascii) 0.3.2, with its display rendered in an SSH terminal on a Windows PC. The owner reported that the camera was simultaneously supplying video to a YouTube livestream via an external streaming pipeline.

## Video demonstration

[Watch DOOM running on the $6 IP camera via SSH (YouTube Shorts)](https://www.youtube.com/shorts/MVJxiNtdoxY)

## Tested environment

| Item | Observed value |
|---|---|
| Camera | QianNiao QN-L23PA0904 |
| Hardware ID | QN-IPC-FH8616 |
| Firmware | 20250721.1640 |
| CPU | Fullhan FH8616, ARMv6L, ARM1176-class, VFP |
| Linux kernel | 4.9.129 |
| System C library | uClibc 0.9.33.2 |
| Linux-visible RAM | 40,988 KiB |
| Available RAM before game launch | 20,052 KiB |
| Swap | None |
| SD card | FAT32, approximately 6.6 GiB free |
| Native framebuffer / V4L2 nodes | Not present in the observed /dev listing |
| Build host | Windows PowerShell 5.1, Zig 0.17.1 |

The camera executes the game engine; the PC displays terminal output and supplies input over an existing authorized SSH connection. This is not a DOOM overlay on the camera's RTSP stream.

## Cross-compiling

Download the upstream DOOM-ASCII source, then run the following from the extracted source directory in PowerShell with Zig installed. The tested upstream Makefile identified version 0.3.2.

```powershell
$makefile = Get-Content Makefile -Raw
$match = [regex]::Match($makefile, '(?ms)^SRC\s*=\s*(.*?)^OBJS\s*=')
$sources = ($match.Groups[1].Value -replace '\\', '') -split '\s+' |
    Where-Object { $_ -match '\.c$' } |
    ForEach-Object { "src/$_" }

zig cc -target arm-linux-musleabi -mcpu=arm1176jzf_s `
    -static -O2 -std=c99 -DNORMALUNIX -DLINUX `
    -D_DEFAULT_SOURCE "-DVERSION=0.3.2" -Isrc `
    @sources -lm -o doom-arm
```

The observed executable size was 3,093,512 bytes. Static musl linking avoids dependence on the camera's older uClibc. The exact upstream commit was not recorded; the byte size is an observation, not a reproducible checksum.

The game also requires a legally obtained IWAD. The test used the original DOOM shareware IWAD obtained from the historical [idgames archive](https://www.gamers.org/pub/idgames/idstuff/doom/), extracted from a gzip file. The observed IWAD size was 4,196,020 bytes; its checksum and exact version were not recorded.

## Running on the camera

Using an existing authorized SSH session, place the compiled executable, the upstream `.default.cfg`, and `doom1.wad` in a separate directory on the SD card. The test used `/mnt/sd/doom`. The camera lacked the remote SCP utility, so the files were transferred using binary-safe SSH standard input redirection on the Windows host. No firmware replacement was needed.

```sh
cd /mnt/sd/doom
export TERM=xterm-256color
./doom-arm -iwad doom1.wad -nosound -chars block -nograd -scaling 6 -warp 1 1
```

The first executable test initialized the DOOM engine and then stopped because the IWAD was absent. After adding the IWAD, the game rendered successfully. The `-warp 1 1` option starts the first level directly rather than waiting at the title screen or attract-mode demo.

## Observations and limitations

- Colour block rendering with scaling 8 and scaling 6 was reported working; the first-level view and HUD were visible in the terminal.
- Higher-detail settings and other rendering options sometimes produced flickering or distorted output. Terminal dimensions, rendering throughput and escape-sequence handling are possible factors, not confirmed causes.
- Sound was disabled. Frame rate, CPU load, memory consumption during gameplay and input responsiveness were not formally benchmarked.
- The owner reported concurrent livestream operation. No independent stream-continuity measurements were collected.
- Native graphical output, direct hardware video encoding of game frames, and DOOM over RTSP remain untested.

## Credits and licensing

DOOM-ASCII is upstream GPL-licensed software. This page documents an experiment and does not redistribute the upstream code, compiled executable, commercial game assets, camera firmware or credentials. Obtain game data from a legitimate source and follow the relevant licenses.
