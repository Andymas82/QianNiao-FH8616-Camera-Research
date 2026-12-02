# Day/night mode and illumination

Tested on personally owned QianNiao QN-L23PA0904 cameras (FH8616, firmware 20250721.1640), using an existing authorized local shell. Other firmware may behave differently.

## Keep daytime colour mode

First record the current settings:

```sh
/app/bin/cmd get_daynight_mode
/app/bin/cmd get_light_mode
```

The following combination was accepted on both test units:

```sh
/app/bin/cmd light_mode 0
/app/bin/cmd daynight_mode 0
sleep 5
/app/bin/cmd get_daynight_mode
/app/bin/cmd get_light_mode
```

The observed return values are **1** for day/night mode and **0** for light mode. Note that the day/night setter argument and getter value differ; do not assume they are interchangeable.

On CAM1, the initial getter values were 3 and 2, respectively. Both commands returned OK and the subsequent getters returned 1 and 0. CAM2 retained colour after dark and after an earlier power cycle. On 2 December 2026, after a boot without the SD card followed by reinsertion and another boot, CAM2 again reported 1 and 0. The setting was not read during the card-free boot itself.

## Illumination observations

Read-only queries on both units after configuration:

```sh
/app/bin/cmd get_gpio_val 19
/app/bin/cmd get_gpio_val 20
```

Both returned 0. These lines were associated with white and infrared illumination in the experiments. CAM2 was also tested with light_mode values 0, 1 and 2 while in forced DAY: neither line became active. Independent IR illumination in colour mode has not been established; do not infer a GPIO control procedure from these observations.

## Verification and limits

Observe actual RTSP video under reduced but nonzero illumination, then repeat the getter checks after a power cycle. CAM1 accepted the configuration without a board.cfg on its card, but its low-light image and persistence after the imaging change remain to be verified. CAM2's latest getter check does not independently establish colour playback after that particular restart. Forced DAY is not a guarantee of useful images in total darkness. The role of each app.cfg option and the exact location of persistent imaging settings remain open.

See [RTSP configuration](rtsp.md) for the SD-card dependency. No firmware modification or direct GPIO writes were performed in the documented CAM1 imaging test.
