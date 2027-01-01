# FAQ

- [Before you start](#before-you-start)
  - [Which head units work?](#which-head-units-work)
  - [Which iPhones work?](#which-iphones-work)
  - [What coding does the car need?](#what-coding-does-the-car-need)
  - [Which USB port do I use?](#which-usb-port-do-i-use)
- [Installing](#installing)
  - [What if my HmiMain build or DSP image is not supported?](#what-if-my-hmimain-build-or-dsp-image-is-not-supported)
  - [Why does the stick do nothing?](#why-does-the-stick-do-nothing)
  - [How do I update to a new release?](#how-do-i-update-to-a-new-release)
- [CarPlay](#carplay)
  - [Which Wi-Fi adapter do I need for wireless?](#which-wi-fi-adapter-do-i-need-for-wireless)
  - [Why does wireless stay at "Connecting" after pairing?](#why-does-wireless-stay-at-connecting-after-pairing)
  - [Why does the phone charge but wired CarPlay never start?](#why-does-the-phone-charge-but-wired-carplay-never-start)
  - [Why is there no microphone in Siri or calls?](#why-is-there-no-microphone-in-siri-or-calls)
  - [Why does the music stop while navigation speaks?](#why-does-the-music-stop-while-navigation-speaks)
- [Other](#other)
  - [Can I use Android Auto and CarPlay on the same CIC?](#can-i-use-android-auto-and-carplay-on-the-same-cic)
  - [What do I put in an issue?](#what-do-i-put-in-an-issue)

## Before you start

### Which head units work?

Only **CIC HIGH** (Navigation Professional). CIC MID (Navigation Business, MOTION maps) has no video decoder, so it
cannot run Android Auto or CarPlay; use a third-party box.

How to tell which one you have:

- **Option code:** `609` (Navigation Professional) is CIC HIGH; `606` (Navigation Business) is not. It is in the car's
  order list (FA), which BimmerCode, E-Sys or a VIN decoder shows.
- **Screen:** CIC HIGH has a wide 8.8" or 10.2" screen. Business has a smaller 6.5" one.
- **Installer:** `CICINFO.TXT` on the stick names the project, e.g. `CicHighEceUsaRoot` on CIC HIGH.

Support depends on the **HmiMain build**, not the car model or the head unit's part number. The supported ones are listed
in [`cpl/README.md`](cpl/README.md#supported-hmimain-builds). To see yours after installing, press Connect once, plug the
install stick in again, and look in `CPLOGS/plugin.log` on it: `HmiMain profile ...` names a supported build. On any other
build Connect shows "Unsupported Version".

### Which iPhones work?

Wired CarPlay needs **iOS 16 or later**.

### What coding does the car need?

`REMOTE_HMI = aktiv` and `SVS = aktiv`, see [`README.md`](README.md#required-cic-coding). Without `REMOTE_HMI` the
plugin installs but never appears under CD/Multimedia. Cars that came without BMW Apps may also need `A4A`, `A4A_REMOTE_APPS`, `TERMINAL_UI` and `CONNECTED_DRIVE` set active.

In BimmerCode both are under Headunit > Expert mode, but they can be in different groups there. Use the search bar to
find them (on an iPhone, swipe down on the list to see it). A coding app can show `aktiv` although the CIC does not have
it: if CarPlay does not appear, read the coding back from the CIC and restart it.

### Which USB port do I use?

The **glovebox** port, for the install stick, the phone cable and the Wi-Fi dongle. On cars with a Combox, the armrest
port goes to the Combox and the CIC never sees the stick.

## Installing

### What if my HmiMain build or DSP image is not supported?

The installer stops with `DSP_IMAGE_UNKNOWN`, or Connect shows "Unsupported Version".
Dump and extract `HmiMain` and `dvd_dm642.bin` as described in
[`cpl/README.md`](cpl/README.md#supported-hmimain-builds), and open an issue with them. Never upload `fs0.img`: it holds
your VIN and other private data. Search the open issues first, because your build may already have been reported.

The 2008 builds 0831B, 0835C and 0846A cannot load plugins at all: update the CIC's software first, no issue needed. On
builds up to B1103 CarPlay works, but a USB hang can need a CIC restart, so an update is recommended there too.

### Why does the stick do nothing?

No progress screen and no `CPLINSTALL.TXT` on the stick afterwards? Check the port, then that the stick is FAT32 and the
zip's contents are at its root, not in a folder. The stick also has to be partitioned as MBR: the CIC runs none of its
scripts from a GPT stick, which Windows may create. It doesn't need to be under 8 GB: 64 GB sticks work too. Plug it in
once the CIC has fully started.

### How do I update to a new release?

Make a new stick with [USB Suite](https://github.com/pyr097/bmw-cic-usb-suite), or put the new release on an empty stick yourself, and plug it in as the first time. You do not have to remove the old version. The
installer replaces only what changed, and keeps your settings and paired phones. A setting you changed in `CPLSET/` on the
old stick has to be changed on the new one too. Auto-open follows the stick: with `CPLSET/autostart.off` there, as the stick
comes, it is off after an update.

The side you drive on comes from the car's coding the first time. If CarPlay's dock is on the wrong side, put a file
`drive.txt` in `CPLSET/` on the stick once, with `0` (left-hand drive) or `1` (right-hand drive), and install again.

## CarPlay

### Which Wi-Fi adapter do I need for wireless?

One with the Realtek **RTL8821CU** chip, such as the TP-Link Archer T2UB Nano or T600UB Nano.
[`cpl/README.md`](cpl/README.md#wireless) lists the ones people have tried. Other chips, including newer Wi-Fi 6 ones
such as the RTL8851BU in the TP-Link Archer TX10UB Nano, do not work: Connect shows "Wi-Fi dongle failed".

### Why does wireless stay at "Connecting" after pairing?

The iPhone shows "Connecting" when it has paired but does not get onto the dongle's Wi-Fi. While the CIC connects, look
in the iPhone's Settings > Wi-Fi for the dongle's network (`BMW`, or the name in `CPLSET/name.txt`). If it is not there,
first check that Wi-Fi is on and airplane mode is off. Some iPhones do not see the channel it uses: put a file
`wifichannel.txt` with `149` in `CPLSET/` on the stick and install again. See [Wireless](cpl/README.md#wireless).

### Why does the phone charge but wired CarPlay never start?

Almost always the cable. Use a real data cable, preferably a short USB 2.0 one, and try a few. Keep the phone unlocked
and give the "Trust This Computer" prompt a minute or two. If the log says `CarPlay mode request failed` on every try,
check the iOS version first: see [Which iPhones work?](#which-iphones-work).

If the cable is fine, reset the iPhone's network settings: Settings > General > Transfer or Reset iPhone > Reset > Reset
Network Settings. That fixed it on two iPhones that never opened their USB network link
([wdijahah/bmw-cic-mmi#167](https://github.com/wdijahah/bmw-cic-mmi/issues/167)). The iPhone forgets its
saved Wi-Fi networks, so have the passwords ready.

### Why is there no microphone in Siri or calls?

Open an issue with `CPLINSTALL.TXT` from the stick.

### Why does the music stop while navigation speaks?

The music is turned down to the car's navigation prompt volume. Turn the volume up while a prompt is playing.

## Other

### Can I use Android Auto and CarPlay on the same CIC?

Yes, one at a time: see [Android Auto and CarPlay together](README.md#android-auto-and-carplay-together). This fork installs
CarPlay only and leaves an Android Auto plugin on the CIC alone.

If Connect says "Turn off Wireless in Android Auto", that plugin has the Wi-Fi dongle: turn its **Wireless** setting off.

If you remove one, the other stays. Installing it again afterwards is recommended, but not required.

### What do I put in an issue?

- Car, year, HmiMain build (from `CPLOGS/plugin.log`, see [Which head units work?](#which-head-units-work)), DSP image (the `IMAGE` line in `CPLINSTALL.TXT`), and the release
  you installed.
- Phone model and OS version, wired or wireless, and which adapter.
- `CICINFO.TXT`, `CPLINSTALL.TXT` and the newest folder in `CPLOGS/` from the stick, after plugging it in once more
  following the problem. Leave its `core` folder out: it holds crash dumps of BMW's software, which are big and may contain
  private data. Logging is on unless you turned it off in Settings or removed `CPLSET/logs.on` before installing.
- If the progress screen did not appear: `CPLSPLASH.TXT` too.

Do not attach `fs0.img`, private keys or certificates.
