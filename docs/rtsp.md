# RTSP playback

The tested main stream uses `rtsp://USER:PASSWORD@CAMERA_IP:8554/profile0`.

Open VLC → Media → Open Network Stream and enter the URL with your own credentials. Alternatively, with FFmpeg installed:

```sh
ffplay -rtsp_transport tcp 'rtsp://USER:PASSWORD@CAMERA_IP:8554/profile0'
```

Playback was demonstrated on the test cameras. The FFplay invocation is a generic example; it has not been separately validated for every platform. Avoid placing actual credentials in shell history or published screenshots. The observed ISP frame rate varied with lighting; the cause and exact encoder output rate require further measurement.
