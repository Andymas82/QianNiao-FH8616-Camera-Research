# Offline AI voice control on the FH8616

Tested on 2026-12-05 on a personally owned QianNiao QN-L23PA0904 running firmware 20250721.1640.

The camera recognizes spoken keywords locally and moves its own PTZ motors. The tested model recognizes English keywords; the recognition language and vocabulary are determined by the trained model, not the camera hardware. No external computer is required for inference or movement after deployment. A Windows PC was used for cross-compilation and installation.

## Architecture

```text
Built-in microphone
  -> local RTSP audio (127.0.0.1:8554)
  -> G.711 A-law decode (8 kHz mono PCM)
  -> resampling to 16 kHz
  -> MFCC features
  -> quantized DS-CNN keyword spotting on ARMv6
  -> command filtering
  -> local ONVIF PTZ (127.0.0.1:6688)
```

The pretrained weights originate from [Arm ML-KWS-for-MCU](https://github.com/ARM-software/ML-KWS-for-MCU), whose deployment implementation uses quantized weights and CMSIS kernels. This experiment used a portable C adaptation for the ARM1176JZF-S, retaining the supplied weights. No model retraining or proprietary camera AI accelerator was required. The upstream project and adapted portions are subject to their applicable licenses (including Apache-2.0).

The exact upstream deployment weights are in [ds_cnn_weights.h](https://github.com/ARM-software/ML-KWS-for-MCU/blob/master/Deployment/Source/NN/DS_CNN/ds_cnn_weights.h), containing quantized weights and biases used by the DS-CNN inference implementation.

## Language and vocabulary

The current English keyword vocabulary is a property of the pretrained model. Other languages or custom keywords could be supported by training or selecting a compatible keyword-spotting model, adapting its preprocessing and output labels as needed, and mapping those labels to PTZ commands. Because the weights in this implementation are compiled into the executable, changing the model requires rebuilding and redeploying it. Other languages have not yet been tested; this is keyword spotting, not general-purpose speech transcription.

## Audio and model

- Audio-only RTSP SETUP and PLAY succeeded over TCP loopback.
- RTP payload type 8: PCMA/8000/1 (G.711 A-law).
- A ten-second recording contained 80,000 decoded samples; speech was clearly audible on one tested unit. The other unit had an apparent microphone fault.
- Model input: 49 frames × 10 MFCC coefficients, 40 ms frames, 20 ms frame shift, 16 kHz audio.
- Model output: 12 classes (silence, unknown, yes, no, up, down, left, right, on, off, stop, go).
- Neural-network scratch buffer in the upstream implementation: 18,304 bytes; this is not total process memory.

## Offline recorded-audio test

A ten-second recording was processed directly on the camera. The spoken sequence was LEFT, RIGHT, UP, DOWN, and all four words were identified in order.

| Word | Peak raw score |
|---|---:|
| LEFT | 127 |
| RIGHT | 127 |
| UP | 108 |
| DOWN | 108 |

Scores are quantized model outputs, not percentages or calibrated probabilities. Weak false predictions also occurred (STOP 23 and ON 58). Processing one one-second window took approximately 492–498 ms of reported CPU time. The diagnostic window step was 250 ms, so this initial offline configuration was not fast enough for continuous processing at that cadence.

## Live recognition and movement

[Video demonstration (YouTube Shorts)](https://www.youtube.com/shorts/YaYvE3pxSgc)

A subsequent native program combined continuous local audio reception with inference, without writing intermediate WAV files. Separate audio and inference threads were used in the experimental implementation. Live recognition produced LEFT and RIGHT outputs; repeated LEFT detections were observed in the initial version.

The PTZ version added local ONVIF movement using profile PROFILE_000 and HTTP Digest authentication. The intended movement settings were speed 0.25, a 350 ms pulse and a subsequent Stop request. A manual test returned:

```text
/app # /mnt/sd/camera_kws_ptz left
PTZ left OK
```

Voice-driven movement was subsequently reported working by the operator. A complete per-command movement transcript and quantitative accuracy measurements have not yet been collected.

## Build and deployment notes

The experimental executable was cross-compiled using Zig 0.17.1:

```powershell
zig cc -target arm-linux-musleabi -mcpu=arm1176jzf_s -static -O3 -I "<ML-KWS-for-MCU>/Deployment/Source/NN/DS_CNN" camera_kws_ptz.c -o camera_kws_ptz -lm -pthread
```

The binary was copied to the microSD card using the existing owner-installed SSH service. On the camera:

```sh
chmod +x /mnt/sd/camera_kws_ptz
/mnt/sd/camera_kws_ptz left
/mnt/sd/camera_kws_ptz
```

Stop the foreground program with Ctrl+C. The original firmware was not replaced or patched for this experiment. Local RTSP and ONVIF must already be enabled. The build command is a record of the experiment, not yet a complete reproducible source release.

## Limitations and next steps

- Test accuracy with more speakers, background noise and repeated commands.
- Measure continuous CPU and memory usage and concurrent livestream stability.
- Verify every direction and STOP individually and tune duplicate suppression.
- Review experimental source and third-party license notices before publishing the source package.
- Keep this feature local to owned devices on a trusted network; no private keys, recordings, proprietary firmware or credentials are included here.
