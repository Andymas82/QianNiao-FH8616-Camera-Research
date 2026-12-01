# SSH research milestone

On 1 December 2026, the owner successfully connected to the second test camera using an owner-installed static ARMv6 Dropbear 2025.88 build, ED25519 public-key authentication and TCP port 2222. The BusyBox shell prompt was `[/app]#` and the session reached root. RTSP and ONVIF remained reachable.

## Deployment record

The experiment involved a FAT32 microSD card and locally supplied Dropbear executable and public key. The original executable and installation script are not redistributed in this initial release: the complete script, build provenance, cold-boot behavior and rollback procedure still need source review. No factory SSH support is implied.

## Connect to an already configured camera

```sh
ssh -p 2222 -i PATH_TO_YOUR_PRIVATE_KEY root@CAMERA_IP
```

Verify the host key independently and use only your own key. Once authenticated, `id`, `uname -a`, `free` and `df -h` are useful read-only verification commands. Do not expose the SSH listener to the Internet. See the [diagnostic script](../scripts/diagnostics/system-info.sh).

## Remaining work

Document the exact reproducible installation and recovery steps after reviewing the original files; verify reboot persistence and binary provenance. Do not assume compatibility with other firmware versions.

## External microSD and archive handling

The deployment experiment used a removable FAT32 microSD card prepared on a PC, not an ordinary network installation. The diagnostic boot log records an SDHC card of approximately 7.42 GiB and a partition `mmcblk0p1`; the card was mounted at `/mnt/sd`. Archive preparation and extraction were part of the experiment. The exact deployment archive name, format, directory layout, extraction location and commands have not yet been recovered from the original installation record. Do not confuse the deployment archive with the upstream source tarball below. These details remain pending verification rather than being presented as tested instructions.

## Binary provenance

- Official Dropbear project: https://matt.ucc.asn.au/dropbear/dropbear.html
- Official source archive for the tested version: https://matt.ucc.asn.au/dropbear/releases/dropbear-2025.88.tar.bz2 (source code, not an executable).
- Third-party static Linux binaries catalog: https://kuba.szczodrzynski.pl/tools/linux-static-binaries/ — select Dropbear under armv6. This is the build provider's own website, not an official Linux or Dropbear distribution channel.

The catalog identifies its ARMv6 build as Dropbear 2025.88, ELF32 ARM EABI5, static PIE, stripped, target ARM1176JZF-S. Published SHA-1: `c26c75d1f2cde163d9f53fcd821f6e3f4ede8602`.

This digest is useful for identifying the historical build, not for establishing trust or proving safety. Prefer independently verified upstream source and a reproducible build; check current upstream security releases before deployment. The repository does not redistribute executable files or private keys.
