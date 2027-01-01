# bmw-cic-mmi: Apple CarPlay for BMW CIC HIGH

> **This version is made and maintained by [pyr097](https://github.com/pyr097), with [Claude](https://claude.ai).** It is based on the original
> [bmw-cic-mmi by wdijahah](https://github.com/wdijahah/bmw-cic-mmi), which grew from
> [AAPlugin by josemalm32](https://github.com/josemalm32/bmw-cic-androidauto).

Apple CarPlay, **by cable or Wi-Fi**, on the factory screen of a BMW with a **CIC HIGH** head unit (2009-2013). No new
screen and no extra box: it is a plugin that runs on the CIC itself and works with the iDrive controller, the
steering-wheel buttons, the speakers and the car's microphone.

Current version: see the [latest release](https://github.com/pyr097/bmw-cic-mmi/releases/latest). This is a community fork, not an official release.

> [!WARNING]
> **Use at your own risk.** Keep a stick with `cic_cpl-recovery.zip`, which removes CarPlay, at hand.

> [!IMPORTANT]
> **Before opening an issue, read the [FAQ](FAQ.md).** Report problems with this fork here, not to the original project.

> [!TIP]
> **Recommended way to install:** [BMW CIC USB Suite](https://github.com/pyr097/bmw-cic-usb-suite), a Windows app that makes the USB stick for you. [How](#recommended-bmw-cic-usb-suite)

**Also using Android Auto?** Both fit on the same CIC: [how to use both](#android-auto-and-carplay-together).

**More for the same screen:** live engine data, fault codes and xDrive control, in [more plugins for your CIC](#more-plugins-for-your-cic).

## How it looks

The plugin adds its pages to the CIC's own menu. Open **CD/Multimedia → Apple CarPlay**:

![CD/Multimedia menu with the Apple CarPlay entry selected](docs/images/menu.png)

| Apple CarPlay page | Phones |
| --- | --- |
| ![Apple CarPlay page: Connect, Disconnect, Phones, Settings and the status line](docs/images/main.png) | ![Phones page: Add a phone, and the paired iPhones](docs/images/phones.png) |
| **Settings** | **Dark mode** |
| ![Settings page: Logging, Auto-open, CIC messages and Dark mode](docs/images/settings.png) | ![Dark mode page: Never, With lights on, At night, Always](docs/images/dark-mode.png) |

Drawings, not photos. The look differs a little between CIC versions.

## Who made what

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

Many more people contributed: see [more credits](#more-credits).

## What is different in this fork

Compared with the original's release 2026.12.19, which is all in here:

**Added**
- **Works next to Android Auto** on the same CIC ([how to use both](#android-auto-and-carplay-together))
- **Progress screen** on the CIC for the installer and the uninstaller
- **MODE button** on the steering wheel can control CarPlay, for example next and previous track (off by default)
- **Held buttons** (MODE and the scroll wheel) act after 0.7 s, not only when let go
- **Wi-Fi channel** 36 or 149, for iPhones that do not see channel 36
- **Comes back after a warning** that closed CarPlay's page, such as the key warning ([on B1107 and B1203 software](cpl/README.md#cic-messages-over-carplay), not tested in a car)
- **Dock on the driver's side:** taken from the car's coding
- **More CIC versions:** `CIC_L5 B1107-501-1123B`, `1123R` and `B1203-490-1203A` (Rolls-Royce) and `B1107-501-1123G` (F20), not tested in a car
- **Builds on Windows** ([how](cpl/README.md#building-on-windows))

**More robust**
- No black or empty CarPlay page after leaving with RADIO, or after coming back and leaving again quickly
- Connect no longer crashes CICs with Asian software
- CarPlay no longer drops when the CIC corrects its clock during a drive
- The microphone waits properly for the speech language on Asian CICs
- A failed or interrupted install does not leave a half-written plugin on the CIC
- Music plays when a rear seat was left on AUX (rear seat entertainment)
- Several crashes and memory errors are gone, for example when choosing a phone during a call
- Safer pairing code, and fuzz tests for the code that takes input from the phone

Full list, and what was left out and why: [CHANGELOG.md](CHANGELOG.md).

## What you get

| | |
|---|---|
| **Video** | H.264 decoded by the CIC's own DSP, 25 fps ([adjustable](cpl/README.md#settings-on-the-stick-cplset)) |
| **Audio** | Music, navigation, Siri and calls through the car speakers |
| **Microphone** | Siri and calls |
| **Controls** | iDrive controller and buttons, steering-wheel voice, phone and skip keys, which you can [change](cpl/README.md#button-remapping-cplsetbuttonstxt) |
| **Car** | Steps aside for reverse camera and PDC, sends the car's position, [dark mode](cpl/README.md#dark-mode) by lights or time of day |
| **Convenience** | Several phones with a main one, optional Auto-open, the page follows the CIC's language |

## Compatibility

**CIC HIGH only** (Navigation Professional, option `609`). NBT, NBT EVO, CIC MID and CCC are not supported.
[Which one do I have?](FAQ.md#which-head-units-work) Wired CarPlay needs iOS 16 or later.

This version is tested in a **BMW E92 330d from 2010**. What counts is the CIC's software, not the car model. The list comes from
the original project and the forks in here:

| CIC software | CarPlay |
|---|---|
| B1107-501-1121A, 1123B, 1123I, 1123L, 1123O, 1123Q, 1123S | Supported, tested in a car |
| B1107-501-1123C, 1123G, all B1203-490, and the Rolls-Royce versions (`CIC_L5`) | Supported, not tested in a car |
| B0909-500-0920E, B1003, B1009, B1103 | Works, not recommended: if the USB link hangs, the CIC may need a restart |
| B1008, B1108-520, B0903 | Not supported: update the CIC first |

The exact versions are in the [full list](cpl/README.md#supported-hmimain-builds). Wireless needs a USB dongle: the
TP-Link Archer T2UB Nano and T600UB Nano work, and [a few others](cpl/README.md#wireless).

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

The CIC must be [supported](#compatibility) and [coded](#required-cic-coding).

### Recommended: BMW CIC USB Suite

[BMW CIC USB Suite](https://github.com/pyr097/bmw-cic-usb-suite) is a free app for Windows 10 and 11 that makes the stick for you, always with the latest
version. Nothing to extract, and nothing to install on the PC.

[![USB Suite: CarPlay](https://raw.githubusercontent.com/pyr097/bmw-cic-usb-suite/main/docs/images/carplay.png)](https://github.com/pyr097/bmw-cic-usb-suite)

1. **[Download BMW-CIC-USB-Suite.exe](https://github.com/pyr097/bmw-cic-usb-suite/releases/latest/download/BMW-CIC-USB-Suite.exe)** and open it. If Windows says it protected your PC, press
   **More info > Run anyway**: the app is not signed.
2. Choose **CarPlay**.
3. Insert a USB stick, tick the red box and press **Erase and make stick**. **Everything on the stick is erased.**
4. With the CIC fully started, plug in the stick and wait until the CIC restarts by itself. Then unplug it, plug in your iPhone, open
   **Multimedia → Apple CarPlay** and select **Connect**.

To remove it, make a stick in the **Uninstall** tab of the app.

### By hand, with the ZIP

**Download the zips from the [releases page](https://github.com/pyr097/bmw-cic-mmi/releases)**, or
[build them yourself](cpl/README.md#building-the-stick). Do not use the green **Code → Download ZIP** button: that is the
source code.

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

### Required CIC coding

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

## Building

You need QNX Momentics 6.3.0 SP3, TI C6000 tools 7.4.24, Python 3.10+ and, on Windows, Git for Windows.

```
git clone --recurse-submodules https://github.com/pyr097/bmw-cic-mmi
```

After a plain clone, run `git submodule update --init --recursive`. Then follow
[building the stick](cpl/README.md#building-the-stick) or [building on Windows](cpl/README.md#building-on-windows).

| Path                                      | What                                                           |
| ----------------------------------------- | -------------------------------------------------------------- |
| [`cpl/`](cpl/README.md)                   | The CarPlay plugin, its installer, settings and build          |
| [`com/c64avc/`](com/c64avc/README.md)     | H.264 High-profile decoder blob for the CIC's DM642 DSP        |
| `com/wireless/realtek/`                   | Realtek's RTL8821CU Wi-Fi and Bluetooth firmware               |
| [`com/instmenu/`](com/instmenu/README.md) | On-screen install menu (source only: not part of the stick built here) |
| [`aa/`](aa/README.md)                     | Mbed TLS and a script encoder the build uses, kept from the original project |
| [`CHANGELOG.md`](CHANGELOG.md)            | Every change in this fork, with its author                     |

## Guides

[FAQ](FAQ.md) · [Wireless](cpl/README.md#wireless) · [Phones](cpl/README.md#phones) · [Dark mode](cpl/README.md#dark-mode) ·
[Buttons](cpl/README.md#button-remapping-cplsetbuttonstxt) · [Settings on the CIC](cpl/README.md#settings-on-the-cic-settings-button) ·
[Settings on the stick](cpl/README.md#settings-on-the-stick-cplset) · [Troubleshooting](cpl/README.md#troubleshooting) ·
[Contributing](CONTRIBUTING.md)

<a id="credits"></a>

## More credits

**Contributors to the original project**, whose work is in here too: SwissTemp, Denis Serdtsev (as4), Szymon Orzeł
(szymon020), Wozzify, dertechnikfrea, Marcin Z (m-zeb), Yoni (ygoz88, gozmanyoni), Z4 E89 CIC tester, Cars Done,
FullBashes, Jokūbas M. (ubis), patrus28, Chad, DotRhAM, Hammad (Hashmi92), Jamesgames323, Kamil Pyszkowski, TWJ1997 and
Tomasz Nguyen.

**Projects it builds on:** [DiPlay](https://github.com/shihabal3amri/DiPlay),
[UxPlay](https://github.com/FDH2/UxPlay) and [playfair](https://github.com/EstebanKubata/playfair),
[Mbed TLS](https://github.com/Mbed-TLS/mbedtls), [lwIP](https://savannah.nongnu.org/projects/lwip/),
[Monocypher](https://monocypher.org/), [FAAD2](https://github.com/FreewareAdvancedAudio/faad2),
[FFmpeg](https://ffmpeg.org/), [Opus](https://opus-codec.org/) and the Linux rtw88 driver and firmware by Realtek.

<a id="licences"></a>

## License

Licences are per directory: `cpl/LICENSE` (GPL-3.0), `com/c64avc/LICENSE` (GPL-3.0), `cpl/src/dsp/LICENSE.md`,
`com/instmenu/LICENSE.md` and `aa/LICENSE.md` (PolyForm Noncommercial 1.0.0) and
`com/wireless/realtek/LICENCE.rtlwifi-firmware.txt`. [`NOTICE`](NOTICE) lists the third-party components.

> Required Notice: Copyright (c) 2026 josemalm32 (https://github.com/josemalm32)

The PolyForm parts are for noncommercial use only: selling them, or devices or installation services that include them,
needs written permission from josemalm32.

This project is not affiliated with BMW or Apple. It contains no BMW firmware. Never operate the screen while driving.
