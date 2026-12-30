# bmw-cic-mmi: Apple CarPlay for the BMW CIC head unit

Wired and wireless Apple CarPlay as a native plugin for the BMW CIC HIGH head unit (2009-2013), installed from a USB
stick. This is a fork of [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi) that joins the CarPlay fixes
and features of several other forks in one branch.

> [!WARNING]
> This merged version has not been tested in a car yet. Build the recovery stick too (`cic_cpl-recovery.zip`, made by
> the same build) and keep it at hand for the first install.

> [!IMPORTANT]
> **Before opening an issue, read the [FAQ](FAQ.md).** Report problems with this fork here, not to the original project.

| Path                                      | What                                                           |
| ----------------------------------------- | -------------------------------------------------------------- |
| [`cpl/`](cpl/README.md)                   | The CarPlay plugin, its installer, settings and build          |
| [`com/c64avc/`](com/c64avc/README.md)     | H.264 High-profile decoder blob for the CIC's DM642 DSP        |
| `com/wireless/realtek/`                   | Realtek's RTL8821CU Wi-Fi and Bluetooth firmware               |
| [`com/instmenu/`](com/instmenu/README.md) | On-screen install menu (source only: not part of the stick built here) |
| [`CHANGELOG.md`](CHANGELOG.md)            | Every change in this fork, with its author                     |

## What changes from the original

Compared with [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi). This fork starts from its development
branch `milestone` as of 30 December 2026 (commit `11a51cf`), which is newer than its `main`, and adds:

**Fixes**

- No black or empty CarPlay page after leaving with RADIO, or after coming back and leaving again quickly.
- CarPlay stays on screen when its page comes back just after the picture went.
- "Video input failed" is shown again when that is the reason nothing appears.
- If the video helper crashes while a new CarPlay start is waiting, the video chip is restarted before that start.
- The Siri and call microphone waits properly for the speech language on Asian CICs, and Connect works meanwhile.
- The installer can run again when CarPlay has never been started.
- Several crashes and memory errors are gone (long log lines, choosing a phone during a call, out-of-memory cases, damaged pair records).
- CIC messages over CarPlay stay off on HmiMain B0909-500-0920E, where they made CarPlay black.

**New**

- The steering wheel's MODE button can control CarPlay, for example next and previous track. Off by default.
- A held MODE button or scroll wheel acts after 0.7 s instead of when it is let go.
- The Wi-Fi channel of the wireless dongle can be set to 36 or 149, for iPhones that do not see channel 36.
- Support for the Rolls-Royce HmiMain `CIC_L5 B1107-501-1123B`.
- The install menu shows whether `SVS` and `MIC_OVER_MOST` are coded right (source only, see the table above).
- The install menu offers CarPlay only, and leaves other plugins on the CIC alone.

**Security and tests**

- Monocypher 4.0.3, which fixes a timing leak in Ed25519 signing.
- A limit on how deeply nested a Bluetooth service reply may be, so a bad one cannot exhaust the stack.
- Fuzz tests for the code that takes input from the phone (`cpl/fuzz/`).

**Building and docs**

- The build runs from Windows PowerShell with Git for Windows: see [Building on Windows](cpl/README.md#building-on-windows).
- Corrected Russian texts, more FAQ answers, and a README for CarPlay only.

[`CHANGELOG.md`](CHANGELOG.md) has the full list, and what was left out and why.

## Getting the sources

```
git clone --recurse-submodules https://github.com/pyr097/bmw-cic-mmi
```

After a plain clone, run `git submodule update --init --recursive`. How to build the stick is in
[`cpl/README.md`](cpl/README.md#building-the-stick).

## Required CIC coding

Code the CIC, then the Combox or MULF2 if the car has one (e.g. with NCS Expert on E-series or E-Sys on F-series), and
restart the CIC:

| Component             | Field           | Set to                                                                 |
| --------------------- | --------------- | ---------------------------------------------------------------------- |
| CIC (`CIC`/`HU_CIC`)  | `REMOTE_HMI`    | `aktiv`                                                                |
| CIC                   | `SVS`           | `aktiv`                                                                |
| CIC                   | `MIC_OVER_MOST` | `aktiv` (`nicht_aktiv` if the microphone is wired directly to the CIC) |
| Combox                | `BT_EIN_AUS`    | `aktiv`                                                                |
| MULF2 High, no TCU    | `MIC_SOURCE`    | `mic_from_wire` (not confirmed on a car yet)                           |
| MULF2 High with a TCU | `MIC_SOURCE`    | `mic_from_most_or_no_mic` (not confirmed on a car yet)                 |
| MULF2 basic           | nothing to code |                                                                        |
| TCU                   | nothing to code |                                                                        |

Without `REMOTE_HMI` CarPlay does not appear in Multimedia. The other fields are for voice/call audio and the
microphone: [Troubleshooting](cpl/README.md#troubleshooting).

## Credits

This fork is mostly other people's work. Thank you to:

| Who | For |
| --- | --- |
| [wdijahah](https://github.com/wdijahah) | The [original project](https://github.com/wdijahah/bmw-cic-mmi), its CarPlay plugin and releases |
| [josemalm32](https://github.com/josemalm32) | [AAPlugin](https://github.com/josemalm32/bmw-cic-androidauto), which the original grew from. The video feeder and DSP loader in `cpl/src/dsp/` are its code |
| [frvnzz](https://github.com/frvnzz) (Franz) | Nearly all the fixes and features this fork adds, from [frvnzz/bmw-cic-mmi](https://github.com/frvnzz/bmw-cic-mmi) |
| [Smart-Zeppelin](https://github.com/Smart-Zeppelin) (Max Val) | The Russian texts, from [Smart-Zeppelin/bmw-cic-mmi](https://github.com/Smart-Zeppelin/bmw-cic-mmi) |
| [zedspeirs-main](https://github.com/zedspeirs-main) | The Bluetooth reply nesting limit, from [zedspeirs-main/bmw-cic-mmi](https://github.com/zedspeirs-main/bmw-cic-mmi) |
| [klappstuhlpy](https://github.com/klappstuhlpy) | [klappstuhlpy/bmw-cic-mmi](https://github.com/klappstuhlpy/bmw-cic-mmi), reviewed for this fork; its phone-state interface is not included |
| jmalm and scrypt_tokens | The install menu |

**Contributors to the original project**, whose work is in here too: SwissTemp, Denis Serdtsev (as4), Szymon Orzeł
(szymon020), Wozzify, dertechnikfrea, Marcin Z (m-zeb), Yoni (ygoz88, gozmanyoni), Z4 E89 CIC tester, Cars Done,
FullBashes, Jokūbas M. (ubis), patrus28, Chad, DotRhAM, Hammad (Hashmi92), Jamesgames323, Kamil Pyszkowski, TWJ1997 and
Tomasz Nguyen.

**Projects it builds on:** [DiPlay](https://github.com/shihabal3amri/DiPlay),
[UxPlay](https://github.com/FDH2/UxPlay) and [playfair](https://github.com/EstebanKubata/playfair),
[Mbed TLS](https://github.com/Mbed-TLS/mbedtls), [lwIP](https://savannah.nongnu.org/projects/lwip/),
[Monocypher](https://monocypher.org/), [FAAD2](https://github.com/FreewareAdvancedAudio/faad2),
[FFmpeg](https://ffmpeg.org/), [Opus](https://opus-codec.org/) and the Linux rtw88 driver and firmware by Realtek.

## Licences

Licences are per directory: `cpl/LICENSE` (GPL-3.0), `com/c64avc/LICENSE` (GPL-3.0), `cpl/src/dsp/LICENSE.md`,
`com/instmenu/LICENSE.md` and `aa/LICENSE.md` (PolyForm Noncommercial 1.0.0) and
`com/wireless/realtek/LICENCE.rtlwifi-firmware.txt`. [`NOTICE`](NOTICE) lists the third-party components.

> Required Notice: Copyright (c) 2026 josemalm32 (https://github.com/josemalm32)

The PolyForm parts are for noncommercial use only: selling them, or devices or installation services that include them,
needs written permission from josemalm32.

This project is not affiliated with BMW or Apple. It contains no BMW firmware.
