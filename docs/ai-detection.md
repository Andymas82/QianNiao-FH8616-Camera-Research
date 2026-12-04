# Built-in AI and object detection

Research date: 2026-12-04. Tested on a test unit, QianNiao QN-L23PA0904 / FH8616, firmware 20250721.1640, with local SSH and cloud disabled during testing. No firmware replacement was required.

## Model files

Three distinct 200772-byte files were extracted from /app/hdt_model and inspected offline.

| File | Header label | MD5 |
|---|---|---|
| model_human_77403532.bin | face | 0dc36ae26ed704dc0f9435ce910741e1 |
| model_human_86185422.bin | headshoulder | aa3ef5b30c8f25bd15afa86890ac8d87 |
| model_human_86185770.bin | person | 783eb51ac3c1ddb31de362d79a2e765b |

The labels are embedded in the binary headers; the model architecture is unknown. Face detection does not imply identity recognition.

The active product profile was verified as PYNWN-01 through /usr/prodid_cur. Its app.cfg contains:

```ini
human_detect=no
human_detect_area=md
human_osd=no
human_threshold=headshoulder:15;person:25
```

Runtime settings differ from these factory defaults. The running camera had motion and human detection enabled.

## Runtime thresholds

```sh
/app/bin/cmd human_get_thresh 0
/app/bin/cmd human_get_thresh 1
/app/bin/cmd human_get_thresh 2
```

| ID | Observed threshold | Tentative mapping |
|---|---:|---|
| 0 | 31 | headshoulder |
| 1 | 41 | person |
| 2 | 20 | face |

The first two thresholds are 16 higher than the corresponding factory values, but the mapping and reason for the difference have not been verified.

## Detector mask

The firmware reports these bits via get_md_type:

| Bit value | Meaning |
|---:|---|
| 1 | Motion |
| 4 | Human |
| 8 | Face |
| 32 | Sound |

The initial mask was 5 (motion + human). Mask 45 (all four bits) was accepted and read back successfully. A sound-only mask of 32 was attempted; independent readback was not captured. The original mask 5 was restored and verified.

## Live diagnostics

Human detection overlays were observed following a person in earlier tests using human_osd. Detailed runtime traces were obtained through the diagnostic mechanism described in [Hidden commands](hidden-commands.md).

Representative output:

```text
profile:1, w:640 ,h:368
hdt_human_detect: motion cell size x:144, y:32, w:160 h:98
human detect model:0 cnt:0
human detect model:1 cnt:0
hdt_check_human_lock: percent=1, g_percent=0, g_config.lock_cnt=0
```

The analysis frame is reported as 640 x 368, whereas the configured secondary stream is 640 x 360. Motion-region coordinates are available locally. The detailed trace captured here contains zero detections for both models; positive model-specific detection counts and confidence values have not yet been captured. Firmware format strings indicate that bounding boxes and confidence may be logged on successful detections.

## Experimental status

| Feature | Evidence / status |
|---|---|
| Motion detection | Demonstrated in live logs |
| Human detection and OSD | Human-following overlay observed in earlier tests; model-specific identification pending |
| Three model files and threshold queries | Verified |
| Local alarm recording | Two 30-second MP4 alarm clips observed on SD |
| Face detection | Command and model discovered; independent detection unverified |
| Vehicle detection | vehicle_onoff 1 accepted; car photo did not produce an observed detection |
| Sound detection | Algorithm and mask discovered; possible alarm recording during sound-only test, not conclusive |
| People counting | people_count string discovered; not tested |
| Human auto-tracking | Mode documented in binary; not independently tested in this session |
| QR scanning | Commands discovered; deliberately not tested |
| Sunlight filtering | Repeated sunny log from service_motion_position; interpretation unverified |

The alarm clips were tagged recordtype 2 and .ala. This is consistent with a generic alarm recording, not proof of a particular trigger. The second clip appeared before the original mask was restored, but no sound-specific event or verified sound-only mask was captured.

The firmware contains service_sound_detect_set_enable, sound_detect_threshold and RMS/dB diagnostic strings. No calibrated sound-level measurement or successful isolated acoustic detection has been established.

The sunny message appears in the motion-processing function, not a confirmed weather service. It may relate to lighting-related false-alarm filtering; machine-code analysis would be needed to establish its meaning.

## Restored state

The final get_md_type returned 5; vehicle detection and verbose human logging were switched off, and pts_stop reported the monitor already stopped. RTSP traffic remained visible. No changes to factory configuration files were made during these tests.

See [Hidden CLI commands](hidden-commands.md) for command syntax and limitations.
