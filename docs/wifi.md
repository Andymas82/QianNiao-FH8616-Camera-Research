# Wi-Fi hardware and capabilities

Tested on 2026-12-05 on one personally owned QianNiao QN-L23PA0904 (FH8616, firmware 20250721.1640).

## Hardware identification

| Item | Observation |
|---|---|
| Chipset | ESWIN ECR6600U |
| Host interface | USB |
| USB VID:PID | 3452:6600 (vendor output was interleaved in the terminal; matches the reference driver) |
| USB product string | 6600U |
| Linux driver | ecrnx |
| Driver build | ECR6600U_V1.1.2B04P01T13_cal |
| Build timestamp | 2024-08-05 02:36:27 CST |
| Radio band | 2.4 GHz only, according to published ECR6600U module specifications |
| Standards | IEEE 802.11b/g/n/ax, according to published specifications |

Selected kernel log excerpts:

```text
[ecrnx] wlan_ecr6600u_usb-ECR6600U_ECR6600U_V1.1.2B04P01T13_cal-build:2024-08-05 02:36:27 CST
ieee80211 phy0: PHY features: [NSS=1][CHBW=40][VHT][HE][BFMEE][MUMIMORX]
ieee80211 phy0: FW features: [BCN][AUTOBCN][HWSCAN][CMON][MROLE][AMPDU][CHNL_CTXT][REORD][P2P][P2P_GO][UMAC][HE][BFMEE][MFP][MU_MIMO_RX]
ieee80211 phy0: HT supp 1, VHT supp 0, HE supp 1
```

These indicate a single spatial stream, HE support and an advertised PHY channel-width capability of 40 MHz. The generic VHT feature flag does not establish 5 GHz support; the driver explicitly reports VHT support as disabled. The actual HE channel width in the test was 20 MHz. Published specifications for the ECR6600U-based reference module specify HE operation at 20 MHz.

## Live connection: Wi-Fi 6 verified

Selected output of `wpa_cli -i wlan0 status`:

```text
freq=2447
mode=station
wifi_generation=6
pairwise_cipher=CCMP
group_cipher=CCMP
key_mgmt=WPA2-PSK
wpa_state=COMPLETED
signal_level=-51
```

Output of `wpa_cli -i wlan0 signal_poll`:

```text
RSSI=-51
LINKSPEED=2664
NOISE=9999
FREQUENCY=2447
WIDTH=20 MHz
CENTER_FRQ1=2447
```

The camera was actually associated using Wi-Fi 6 (802.11ax), on channel 8 of the 2.4 GHz band, with 20 MHz channel width and RSSI of -51 dBm. The raw LINKSPEED and NOISE values are not credible as conventional Mbps and dBm measurements; their encoding or driver reporting behavior has not been established. No throughput benchmark was performed.

## Driver configuration

`/lib/firmware/wifi_ecr6600u.cfg` contained:

```ini
DRIVER_LOG_LEVEL=0x10800f
FW_LOG_LEVEL=2
FW_LOG_TYPE=0
```

Only logging settings were observed in this file. No radio-band configuration was found there.

## Reproducing the read-only diagnostics

```sh
dmesg | grep -iE 'ecrnx|80211|wlan'
cat /sys/bus/usb/devices/1-1/idVendor
cat /sys/bus/usb/devices/1-1/idProduct
cat /sys/bus/usb/devices/1-1/product
cat /lib/firmware/wifi_ecr6600u.cfg
wpa_cli -i wlan0 status
wpa_cli -i wlan0 signal_poll
```

The USB device path may vary. The stock shell did not have iwconfig. No settings were changed during these tests. Local network identifiers have been omitted from the published output.

## Can it use 5 GHz?

Wi-Fi generation and radio frequency are different properties. Wi-Fi 6 can operate on 2.4 GHz. The ECR6600U-based module specifications describe a single-band 2.4 GHz radio (2.4–2.4835 GHz), so 5 GHz support is not expected to be achievable by firmware changes alone. The exact camera module PCB part number has not been independently identified, and alternative radio hardware has not been tested.

## Monitor mode capability (2026-12-07)

A read-only diagnostic on one personally owned unit confirmed that the installed stock ECR6600U driver advertises monitor mode through the Linux nl80211 interface. A temporary ARMv6 diagnostic executable (`wifi_probe`) queried the registered wireless PHY without changing interface modes, radio settings, driver or firmware.

Selected output:

```text
nl80211 family: 19
PHY: phy0
Supported interface modes:
  managed
  AP
  AP_VLAN
  monitor
  P2P-client
  P2P-GO
```

The reported frequencies were 2412–2472 MHz in 5 MHz steps, plus 2484 MHz. No 5 GHz frequencies were advertised. Reported frequencies do not imply that every channel is legally usable in the current regulatory domain.

Both wlan0 and wlan1 resolve to the same physical radio (phy0). During testing wlan0 was associated and wlan1 was down with zero traffic. The loaded driver exposed these symbols:

```text
ecrnx_cfg80211_set_monitor_channel
ecrnx_send_config_monitor_req
ecrnx_cfg80211_change_iface
ecrnx_cfg80211_add_iface
```

The radio firmware reported version 1.1.2B04P01T13. The stock iwpriv utility did not expose a dedicated monitor or sniffer command. The probe detected interface-combination attributes but did not decode them.

| Finding | Status |
|---|---|
| Monitor mode advertised by installed driver | Verified via nl80211 |
| Actual reception of raw 802.11 frames | Not tested |
| Concurrent station and monitor operation | Not established |
| Collection or cloud transmission of radio metadata | No evidence obtained |

### Diagnostic source code

The original tested [wifi_probe.c](../scripts/wifi_probe.c) is available for inspection. It is an ARM EABI, libc-free diagnostic prototype that requests generic netlink family information and an nl80211 wireless PHY dump only. It does not activate monitor mode, capture wireless frames, or send data to an external server. The interface-combination decoder is incomplete; the source is specific to the tested ARM/Linux environment. No precompiled executable is distributed here.

### Security implications

If operational, monitor mode could expose nearby wireless metadata such as transmitter identifiers, frame timing, activity and potentially signal strength. This could create privacy risks when combined with the camera's existing audio, video and person-detection capabilities. Encryption limits access to protected payloads; monitor mode does not by itself reveal passwords or decrypt HTTPS or WPA-protected traffic. MAC randomization also limits device tracking.

Driver capability alone is not evidence of surveillance, a backdoor, or collection by the manufacturer. No monitor interface was activated and no wireless frames were captured in this experiment. Further operational testing should be confined to an isolated, authorized test network. Network isolation and blocking unnecessary outbound internet access can reduce exposure but cannot prevent passive radio reception.

## References

- [ESWIN Linux driver repository](https://github.com/eswincomputing/eswin_6600u) — reference source, not a verified exact match to the camera's installed build.
- [Reference USB device ID table](https://github.com/eswincomputing/eswin_6600u/blob/master/usb/usb.c#L1102).
- [LB-LINK BL-M6600XU2 ECR6600U module specifications](https://www.lb-link.com/M6600XU2-1T1R-802-11b-g-n-ax-WiFi-6-Module-pd558066668.html) — chipset-based reference module, not an identification of the camera's exact PCB module.
