# SSH research milestone

## Experimental procedure — use at your own risk

This research is provided for informational and educational purposes only. The reported experiment was performed on a personally owned QianNiao QN-L23PA0904 camera (hardware ID QN-IPC-FH8616), running firmware version 20250721.1640.

Compatibility with other models, hardware revisions or firmware versions is not guaranteed. Modifying embedded devices may cause malfunction, data loss or permanent damage. Only perform experiments on devices you own or have explicit permission to investigate. Any modifications are performed at your own risk. To the extent permitted by applicable law, the authors accept no liability for device damage, data loss or misuse.

Keep research devices on an isolated local network, verify software provenance and retain a recovery plan. This notice does not override applicable law or third-party license terms.

On 1 December 2026, the owner successfully connected to the second test camera using an owner-installed static ARMv6 Dropbear 2025.88 build, ED25519 public-key authentication and TCP port 2222. The BusyBox shell prompt was `[/app]#` and the session reached root. RTSP and ONVIF remained reachable.

## Deployment record

The experiment involved a FAT32 microSD card and locally supplied Dropbear executable and public key. The original executable and installation script are not redistributed in this initial release: cold-boot behavior and rollback procedure still need verification. No factory SSH support is implied.

## Connect to an already configured camera

```sh
ssh -p 2222 -i PATH_TO_YOUR_PRIVATE_KEY root@YOUR-CAM-IP
```

Verify the host key independently and use only your own key. Once authenticated, `id`, `uname -a`, `free` and `df -h` are useful read-only verification commands. Do not expose the SSH listener to the Internet. See the [diagnostic script](../scripts/diagnostics/system-info.sh).

## Remaining work

Document the exact reproducible installation and recovery steps after reviewing the original files; verify reboot persistence and binary provenance. Do not assume compatibility with other firmware versions.

## External microSD and archive handling

The deployment experiment used a removable FAT32 microSD card prepared on a PC, not an ordinary network installation. The diagnostic boot log records an SDHC card of approximately 7.42 GiB and a partition `mmcblk0p1`; the card was mounted at `/mnt/sd`. The separate unpacking experiment concerned UPX-packed vendor executables, not a confirmed SSH deployment archive. See [firmware binary unpacking](firmware-unpacking.md). The original deployment transcript confirms use of an external card, a delayed background startup, a temporary working directory and a key-only SSH listener. The original script has now been recovered; cold-boot persistence and recovery remain unverified.

## Binary provenance

- Official Dropbear project: https://matt.ucc.asn.au/dropbear/dropbear.html
- Official source archive for the tested version: https://matt.ucc.asn.au/dropbear/releases/dropbear-2025.88.tar.bz2 (source code, not an executable).
- Third-party static Linux binaries catalog: https://kuba.szczodrzynski.pl/tools/linux-static-binaries/ — select Dropbear under armv6. This is the build provider's own website, not an official Linux or Dropbear distribution channel.

The catalog identifies its ARMv6 build as Dropbear 2025.88, ELF32 ARM EABI5, static PIE, stripped, target ARM1176JZF-S. Published SHA-1: `c26c75d1f2cde163d9f53fcd821f6e3f4ede8602`.

This digest is useful for identifying the historical build, not for establishing trust or proving safety. Prefer independently verified upstream source and a reproducible build; check current upstream security releases before deployment. The repository does not redistribute executable files or private keys.

## Recovered deployment observations

The original Windows PowerShell transcript confirms that the external FAT32 microSD was prepared using ASCII text with LF line endings. The experiment used an owner-supplied Dropbear executable and public key. The startup script waited 30 seconds, copied the executable and key into `/tmp/camssh`, applied restrictive file permissions, checked the key was nonempty, and recorded startup diagnostics to `ssh_server.log` on the card. The server used public-key authentication only, disabled port forwarding, listened on the camera's local address at port 2222, and set a 600-second idle timeout.

Replace `YOUR-CAM-IP` in connection examples with the actual local IP address of your camera. The complete device-specific bootstrap is not published here; the connection example assumes an already authorized and configured SSH service. No private keys or device addresses are included.
