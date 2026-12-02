# RTSP playback

## SD card application configuration

On CAM2 (QN-L23PA0904, firmware 20250721.1640), the working local-stream configuration was recovered directly from its FAT32 microSD card on 2 December 2026. The file is located at `.appcfg/QN-L23PA0904/app.cfg` relative to the card root (`/mnt/sd` on the camera).

Create the directories and save the following text as `app.cfg`, using ASCII without BOM, LF line endings and a final LF (86 bytes):

```ini
onvif=yes
rtsp_enable=yes
cloud_enable=no
cloud_qn=no
cloud_zn=no
smart_ir=no
web=yes
```

For an owned camera, power it off before inserting the card, then start it on a trusted isolated LAN. Check that TCP port 8554 is reachable and open the stream in VLC as described below. ONVIF was observed on TCP 6688. Do not forward camera ports to the internet.

This is the exact configuration observed on the working CAM2, not proof that every option is necessary or that every setting is honored. `board.cfg` was part of separate experiments; its usefulness was not confirmed and it is not recommended for replication. `smart_ir=no` alone does not establish permanent colour mode. The exact persistent colour-mode procedure remains to be documented. CAM1's card file was recreated at 86 bytes, but boot and playback with this configuration have not yet been verified.

## Playback

The tested main stream uses `rtsp://USER:PASSWORD@YOUR-CAM-IP:8554/profile0`.

Open VLC → Media → Open Network Stream and enter the URL with your own credentials. Alternatively, with FFmpeg installed:

```sh
ffplay -rtsp_transport tcp 'rtsp://USER:PASSWORD@YOUR-CAM-IP:8554/profile0'
```

Playback was demonstrated on the test cameras. The FFplay invocation is a generic example; it has not been separately validated for every platform. Avoid placing actual credentials in shell history or published screenshots. The observed ISP frame rate varied with lighting; the cause and exact encoder output rate require further measurement.

## Factory RTSP credentials

Previously documented by other researchers and confirmed to work on our test cameras:

| Setting | Value |
|---|---|
| Username | `admin` |
| Password | `admin123456` |
| Port | `8554` |
| Stream path | `/profile0` |

Example for your own camera:

```text
rtsp://admin:admin123456@YOUR-CAM-IP:8554/profile0
```

These are previously reported credentials, not an original discovery of this project. The original research reference has not yet been identified. Change the default password where supported and keep the camera on a trusted local network. Compatibility with other firmware versions is not guaranteed.

Replace `YOUR-CAM-IP` with the actual local IP address of your camera.
