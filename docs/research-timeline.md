# Research timeline

- November 2026: local RTSP playback and PTZ control demonstrated using Windows PowerShell and Android Termux with two cameras.
- 28 November: orientation difference investigated; image-flip and persistence tests planned.
- 1 December: embedded Linux diagnostics recorded, including FH8616/GC2375 and lighting-dependent ISP frame rates. SSH key login to the second camera confirmed; RTSP and ONVIF remained reachable.

- 1 December, evening: CAM2 remained in colour approximately two hours after sunset; colour video returned after a full power cycle with the microSD card installed. SSH returned but initially presented a changed server host key. Diagnostics identified volatile host-key storage. The owner preserved the server identity in persistent storage and updated the startup configuration. A subsequent restart and SSH uptime check succeeded without another host-key warning. At that point CAM1 replication and recovery testing remained pending.

- 2 December: CAM1 replicated key-only SSH startup and stable server identity after restart with a nominal 256 MB FAT32 card. RTSP and ONVIF ports were reachable. Forced DAY commands returned expected values on both units. CAM2 retained these values after a card-free boot followed by reinsertion and restart. Without the card CAM2 answered ping but RTSP, ONVIF and SSH were unavailable. Factory configuration defaults were compared without editing them. CAM1 low-light playback and imaging persistence, independent IR illumination and card-free local services remain open.

This is a reconstructed summary of experimental notes, not a raw laboratory log. Unresolved tests are deliberately not marked successful.
