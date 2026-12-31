# bmw-cic-mmi: Apple CarPlay for the BMW CIC head unit

Wired and wireless Apple CarPlay as a native plugin for the BMW CIC HIGH head unit (2009-2013), installed from a USB
stick.

**This version is made and maintained by [pyr097](https://github.com/pyr097), with [Claude](https://claude.ai).** It is based
on the original [bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi) by [wdijahah](https://github.com/wdijahah), which grew
from [AAPlugin](https://github.com/josemalm32/bmw-cic-androidauto) by [josemalm32](https://github.com/josemalm32).

What pyr097 and Claude added:

- The best CarPlay fixes and features of several forks, joined and checked in one version.
- CarPlay and Android Auto on the same CIC: [how to use both](#android-auto-and-carplay-together).
- The progress screen in CarPlay's installer and uninstaller, based on AAPlugin's.
- Fixes of its own, such as CarPlay no longer depending on the CIC's clock by cable, and a build that runs on Windows.

Everyone else whose work is in here is in the [credits](#credits).

The plugin adds its pages to the CIC's own menu. Open **CD/Multimedia → Apple CarPlay**:

![CD/Multimedia menu with the Apple CarPlay entry selected](docs/images/menu.png)

| Apple CarPlay page | Phones |
| --- | --- |
| ![Apple CarPlay page: Connect, Disconnect, Phones, Settings and the status line](docs/images/main.png) | ![Phones page: Add a phone, and the paired iPhones](docs/images/phones.png) |
| **Settings** | **Dark mode** |
| ![Settings page: Logging, Auto-open, CIC messages and Dark mode](docs/images/settings.png) | ![Dark mode page: Never, With lights on, At night, Always](docs/images/dark-mode.png) |

Drawings, not photos. The look differs a little between CIC versions.

**More for the same screen:** live engine data, fault codes and xDrive control, in [more plugins for your CIC](#more-plugins-for-your-cic).

> [!WARNING]
> **Use at your own risk.** Keep a stick with `cic_cpl-recovery.zip`, which removes CarPlay, at hand.

> [!IMPORTANT]
> **Before opening an issue, read the [FAQ](FAQ.md).** Report problems with this fork here, not to the original project.

| Path                                      | What                                                           |
| ----------------------------------------- | -------------------------------------------------------------- |
| [`cpl/`](cpl/README.md)                   | The CarPlay plugin, its installer, settings and build          |
| [`com/c64avc/`](com/c64avc/README.md)     | H.264 High-profile decoder blob for the CIC's DM642 DSP        |
| `com/wireless/realtek/`                   | Realtek's RTL8821CU Wi-Fi and Bluetooth firmware               |
| [`com/instmenu/`](com/instmenu/README.md) | On-screen install menu (source only: not part of the stick built here) |
| [`aa/`](aa/README.md)                     | Mbed TLS and a script encoder the build uses, kept from the original project |
| [`CHANGELOG.md`](CHANGELOG.md)            | Every change in this fork, with its author                     |

## What changes from the original

Compared with [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi). This fork has everything in its
release 2026.12.19 (30 December 2026), and adds:

**Fixes**

- No black or empty CarPlay page after leaving with RADIO, or after coming back and leaving again quickly.
- CarPlay stays on screen when its page comes back just after the picture went.
- "Video input failed" is shown again when that is the reason nothing appears.
- If the video helper crashes while a new CarPlay start is waiting, the video chip is restarted before that start.
- The Connect button no longer crashes CICs with Asian software.
- The Siri and call microphone waits properly for the speech language on Asian CICs, and Connect works meanwhile.
- The installer can run again when CarPlay has never been started.
- CarPlay no longer drops when the CIC corrects its clock during a drive.
- Several crashes and memory errors are gone (long log lines, choosing a phone during a call, out-of-memory cases, damaged pair records).
- CIC messages over CarPlay stay off on HmiMain B0909-500-0920E, where they made CarPlay black.

**New**

- The steering wheel's MODE button can control CarPlay, for example next and previous track. Off by default.
- A held MODE button or scroll wheel acts after 0.7 s instead of when it is let go.
- The installer and the uninstaller show a progress screen on the CIC.
- The Wi-Fi channel of the wireless dongle can be set to 36 or 149, for iPhones that do not see channel 36.
- Support for the HmiMain builds `CIC_L5 B1107-501-1123B` (Rolls-Royce) and `B1107-501-1123G` (F20, not tested in a car).
- The install menu shows whether `SVS` and `MIC_OVER_MOST` are coded right (source only, see the table above).
- The install menu offers CarPlay only, and leaves other plugins on the CIC alone.
- Works next to an Android Auto plugin on the same CIC: [how to use both](#android-auto-and-carplay-together).

**Security and tests**

- Monocypher 4.0.3, which fixes a timing leak in Ed25519 signing.
- A limit on how deeply nested a Bluetooth service reply may be, so a bad one cannot exhaust the stack.
- Fuzz tests for the code that takes input from the phone (`cpl/fuzz/`).

**Building and docs**

- The build runs from Windows PowerShell with Git for Windows: see [Building on Windows](cpl/README.md#building-on-windows).
- Corrected Russian texts, more FAQ answers, and a README for CarPlay only.

[`CHANGELOG.md`](CHANGELOG.md) has the full list, and what was left out and why.

## More plugins for your CIC

Your CIC can do more than CarPlay. These plugins run on the original screen too, with the iDrive controller, and need no phone.
They are my versions of the originals by [josemalm32](https://github.com/josemalm32):

| [Live Monitor](https://github.com/pyr097/cic-live-monitor): live engine data | [Live Monitor](https://github.com/pyr097/cic-live-monitor): fault codes |
| --- | --- |
| [![Live Monitor: power and torque gauges](https://raw.githubusercontent.com/pyr097/cic-live-monitor/main/docs/images/drive-gauges.png)](https://github.com/pyr097/cic-live-monitor) | [![Live Monitor: fault codes of the engine](https://raw.githubusercontent.com/pyr097/cic-live-monitor/main/docs/images/faults-list.png)](https://github.com/pyr097/cic-live-monitor#fault-codes) |
| **[Live Monitor](https://github.com/pyr097/cic-live-monitor): particulate filter** | **[xDrive](https://github.com/pyr097/cic-xdrive): switch it off and on** |
| [![Live Monitor: particulate filter](https://raw.githubusercontent.com/pyr097/cic-live-monitor/main/docs/images/dpf.png)](https://github.com/pyr097/cic-live-monitor#dpf-history) | [![xDrive: main page](https://raw.githubusercontent.com/pyr097/cic-xdrive/main/docs/images/main.png)](https://github.com/pyr097/cic-xdrive) |

- **[Live Monitor](https://github.com/pyr097/cic-live-monitor)** shows power, torque, boost, temperatures and the particulate filter live, warns you with pop-ups,
  and reads and clears the fault codes of the car. You can also [design your own screens](https://pyr097.github.io/cic-live-monitor/editor.html).
- **[xDrive](https://github.com/pyr097/cic-xdrive)** switches xDrive off and on, watches the transfer case and clears DSC faults. Read its warnings first: it
  changes a safety system, not every car can be switched, and the switching has not yet been confirmed on a car.
- **[CFW](https://github.com/pyr097/cic-plugin-framework)** is what both run on. It adds an app manager to **Settings** on the CIC. Install it first, or
  put it on the same stick with them.

CFW and its plugins need a stick of their own: do not mix them with the files of CarPlay.
**[USB Suite](https://github.com/pyr097/bmw-cic-usb-suite)**, a Windows app, makes the stick for any of these projects, always with the latest versions.

*Pictures rendered on a PC.*

## Install

**Download the zips from the [releases page](https://github.com/pyr097/bmw-cic-mmi/releases)**, or
[build them yourself](cpl/README.md#building-the-stick). Do not use the green **Code → Download ZIP** button: that is the
source code.

You need a **CIC HIGH** with the [coding below](#required-cic-coding). NBT, NBT EVO, CIC MID and CCC are not supported.

1. Extract `cic_cpl-<version>.zip` to the root of an empty FAT32 USB stick.
2. Start the car and wait until the CIC has **fully started**.
3. Plug in the stick. The screen shows the progress. Do not switch the car off or pull the stick: the CIC restarts by itself
   when it is done.
   | While it installs | When it is done |
   | --- | --- |
   | ![Installer screen: INSTALLING, COPYING FILES](docs/images/install.png) | ![Installer screen: INSTALLED, DONE - RESTARTING CIC](docs/images/installed.png) |

4. Unplug the stick, plug in your iPhone, open **Multimedia → Apple CarPlay** and select **Connect**.

The report is in `CPLINSTALL.TXT` on the stick. To update, install the new zip the same way.

**Remove it** with `cic_cpl-recovery.zip` on an empty FAT32 stick, plugged in the same way. It shows its progress too,
and copies the logs to the stick first.

## Android Auto and CarPlay together

You can have both on one CIC, together with [AAPlugin](https://github.com/pyr097/bmw-cic-androidauto) (Android Auto). Each
has its own entry under **Multimedia**. Only one can run at a time.

**Install both**

1. Install one, and wait until the CIC has restarted.
2. Empty the stick, extract the other zip to it, and install that one the same way.

Never put both zips on one stick: they use the same file names, so one would overwrite the other. The order does not matter.

**Remove one of them**

Each uninstaller removes only its own plugin, so the other one stays on the CIC. Installing the other one again afterwards is
**recommended, but not required**.

**Switch between them**

| You used | You want | Do this |
| --- | --- | --- |
| CarPlay | Android Auto | Press **Disconnect** in CarPlay, wait until it has closed, then open Android Auto. No restart |
| Android Auto | CarPlay | Press **Connect** in CarPlay and choose **Restart now**. After the restart CarPlay connects by itself |

![Restart page: Android Auto was used. The CIC must restart to open CarPlay. Restart now, Cancel](docs/images/restart.png)

If you open Android Auto while CarPlay still runs, CarPlay closes itself and offers a restart. The picture can freeze until
then.

**Settings to check in Android Auto**

- **Wireless:** one Wi-Fi dongle serves only one of them. Turn this off to use wireless CarPlay. Leave it on for wireless
  Android Auto, and use CarPlay by cable.
- **Autoconnect:** when on, an Android phone can start Android Auto while CarPlay runs. Turn it off if you do not want that.

## Getting the sources

```
git clone --recurse-submodules https://github.com/pyr097/bmw-cic-mmi
```

After a plain clone, run `git submodule update --init --recursive`. How to build the stick is in
[`cpl/README.md`](cpl/README.md#building-the-stick).

## Required CIC coding

Code the CIC, then the Combox if the car has one (e.g. with NCS Expert on E-series or E-Sys on F-series), and
restart the CIC:

| Component             | Field           | Set to                                                                 |
| --------------------- | --------------- | ---------------------------------------------------------------------- |
| CIC (`CIC`/`HU_CIC`)  | `REMOTE_HMI`    | `aktiv`                                                                |
| CIC                   | `SVS`           | `aktiv`                                                                |
| CIC                   | `MIC_OVER_MOST` | `aktiv` (`nicht_aktiv` if the microphone is wired directly to the CIC) |
| Combox                | `BT_EIN_AUS`    | `aktiv`                                                                |
| MULF2 basic           | nothing to code |                                                                        |
| TCU                   | nothing to code |                                                                        |

Without `REMOTE_HMI` CarPlay does not appear in Multimedia. The other fields are for voice/call audio and the
microphone: [Troubleshooting](cpl/README.md#troubleshooting).

## Credits

Most of the code comes from the original project and the forks below. Thank you to:

| Who | For |
| --- | --- |
| [pyr097](https://github.com/pyr097), with [Claude](https://claude.ai) | This version: joining the forks, using it next to Android Auto, the installer screens, the Windows build, further fixes, documentation and releases |
| [wdijahah](https://github.com/wdijahah) | The [original project](https://github.com/wdijahah/bmw-cic-mmi), its CarPlay plugin and releases |
| [josemalm32](https://github.com/josemalm32) | [AAPlugin](https://github.com/josemalm32/bmw-cic-androidauto), which the original grew from. The video feeder, the DSP loader and the installer's progress screen in `cpl/src/dsp/` are its code |
| [frvnzz](https://github.com/frvnzz) (Franz) | Nearly all the fixes and features this fork adds, from [frvnzz/bmw-cic-mmi](https://github.com/frvnzz/bmw-cic-mmi) |
| [Smart-Zeppelin](https://github.com/Smart-Zeppelin) (Max Val) | The Russian texts, from [Smart-Zeppelin/bmw-cic-mmi](https://github.com/Smart-Zeppelin/bmw-cic-mmi) |
| [zedspeirs-main](https://github.com/zedspeirs-main) | The Bluetooth reply nesting limit, from [zedspeirs-main/bmw-cic-mmi](https://github.com/zedspeirs-main/bmw-cic-mmi) |
| [klappstuhlpy](https://github.com/klappstuhlpy) | [klappstuhlpy/bmw-cic-mmi](https://github.com/klappstuhlpy/bmw-cic-mmi), reviewed for this fork; its phone-state interface is not included |
| 9gga | The HmiMain `B1107-501-1123G` addresses |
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
