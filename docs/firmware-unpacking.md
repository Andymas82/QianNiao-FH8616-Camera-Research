# Firmware binary unpacking with UPX

This experiment concerns compressed vendor executables extracted from the camera, not the SSH deployment package.

## Observations

Both packed files have little-endian ELF32 ARM headers and contain the UPX! signature at byte offset 152. Neither supplied unpacked counterpart contains that signature.

| File | Packed bytes | Unpacked bytes |
|---|---:|---:|
| apollo | 1147940 | 3176960 |
| dev_ctrl | 43000 | 100312 |

## Offline unpacking on Windows

Obtain UPX (Ultimate Packer for eXecutables) from its [official project website](https://upx.github.io/). The supplied Windows tool was inspected as a PE executable, but its version and authenticity were not verified or executed.

With trusted UPX and local copies of the original files in the working directory, the standard commands are:

```powershell
.\upx.exe -d apollo -o apollo_unpacked
.\upx.exe -d dev_ctrl -o dev_ctrl_unpacked
```

These commands describe the standard UPX workflow; the original command transcript was not recovered and the unpacking was not independently repeated during this review. Keep the original files unchanged and perform analysis offline.

## SHA-256 fingerprints

| File | SHA-256 |
|---|---|
| apollo (packed) | 8bdc4f179b837038531ea900ac74001c26a4f2c5cd50c9c2bb5a2b10efb020b6 |
| apollo (unpacked) | ec885ef3d0a99d639525b915e70d4a8b6a9b908168b174bb9f04942b0a386b3d |
| dev_ctrl (packed) | 95d94885a10f58c99d110834e7486f85b59e0425a90b9b2ceef3c392f1780fce |
| dev_ctrl (unpacked) | e771b0cd706ca7f1b42fd85269868a9ac9c1eb4aaecbffd3e62bf9c5d60ee6d4 |

Sizes, ELF headers, signature offsets and hashes were verified directly against the four supplied files.

## Scope

Unpacking enables offline examination of executable structure, strings and imported libraries. The vendor binaries and supplied Windows executable are not redistributed. Successful execution of the unpacked files on the camera has not been established.
