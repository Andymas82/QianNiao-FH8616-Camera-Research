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
