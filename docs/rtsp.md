# RTSP playback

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
