# Changelog

Changes in this fork, compared with [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi). The commit in
brackets is the original one; its author is kept in the git history.

## 2027.1.1.1

### Added

- Support for the Rolls-Royce HmiMain `CIC_L5 B1107-501-1123R` Build 43 (front units), with the DSP image `2363004`. Every address was checked against BMW's HmiMain of this build, but it was not tested in a car. CarPlay comes back after a CIC message there too.

### Changed

- READMEs: CarPlay comes back after a CIC message on more builds than written for 2027.1.1, `B1107-501-1121A` and `1123L` and `B1203-490-1135A`, `1143A` and `1207A` among them. The code is the same.

## 2027.1.1

All from [frvnzz](https://github.com/frvnzz/bmw-cic-mmi), none of it in a release there yet. Not tested in a car.

### Fixed

- CarPlay comes back by itself after a CIC message that closed its page, such as the key warning, unless you went elsewhere meanwhile. On HmiMain B1107 and B1203 (the builds checked are in [cpl/README.md](cpl/README.md#cic-messages-over-carplay)) (`b5f3a93`, `1a3a90c`, `feae649`).
- Cars with rear seat entertainment: CarPlay's music was silent while a rear seat was on AUX front. That seat's AUX is released when CarPlay starts (`e9ed558`).
- A failed copy to the flash, or a car switched off during it, no longer leaves a cut-off plugin. A flash that cannot be written no longer restarts the CIC at every install (`3291018`, `8e10962`, `55d8b4d`).
- The microphone works on HmiMain `B1107-501-1123B` (F10) when the CIC has no voice for its menu language (`d4d992b`).
- The log no longer says that a send to the wireless dongle has waited 4294967292 ms (`4171cb4`).

### Added

- Support for the Rolls-Royce HmiMain `CIC_L5 B1203-490-1203A` Build 75 (`2614a83`).
- The side CarPlay puts its dock on comes from the car's coding, when the CIC has no `drive.txt` yet. The stick has none any more, so an update keeps the side that is set (`de82859`).

### Changed

- The iPhone no longer sends the cover of every track, about 100 KB that nothing showed. On wireless that shared the link with the music (`a50e7a1`).
- BMW's crash dumps that are on the stick already are not copied to it again (`4bfa7aa`).
- READMEs and FAQ: a table of the Wi-Fi dongles people have tried, and leave the `core` folder out of an issue (`6526cd7`, `6181da3`, `35c830e`).

### Left out

- Deleting BMW's crash dumps from the install menu (`f4c40d0`, `f9abd7c`, `836dd3e`): the stick here has no install menu.

## 2026.12.31

### Fixed

From [frvnzz](https://github.com/frvnzz/bmw-cic-mmi):

- The Connect button no longer crashes the CIC on Asian software. CarPlay asked the car's navigation for the position straight from the button (`8ff1a5c`).

### Changed

- FAQ: reset the iPhone's network settings when wired CarPlay never starts and the cable is fine (frvnzz, `d0ec128`).
- README: pictures of the CarPlay pages and of the installer, in the same style as the Android Auto project's.
- READMEs, FAQ and issue forms describe this fork as it is: no on-screen install menu, who makes this version, and how CarPlay works next to Android Auto.

## 2026.12.30.2

### Added

- The uninstaller (`cic_cpl-recovery.zip`) shows the same progress screen as the installer.

## 2026.12.30.1

### Fixed

From [pyr097's AAPlugin](https://github.com/pyr097/bmw-cic-androidauto) (Android Auto):

- Wireless: lwIP's timers and receive timeouts no longer depend on the CIC's clock. When the CIC set its clock back during a drive, a quiet phone could be dropped (`bb04a0a`).

New in this fork:

- The same for the cable's connection (usbmux) and the iAP2 tunnel inside AirPlay, which waited on the CIC's clock too.

### Added

- The installer shows its progress on the CIC's screen, then `DONE - RESTARTING CIC`, `ALREADY UP TO DATE` or what went wrong. The screen is AAPlugin's (`aapsplash`). If it cannot be drawn, the install goes on without it.
- Support for HmiMain `B1107-501-1123G` Build 21 (F20), not tested in a car: the addresses are by 9gga, from [AAPlugin](https://github.com/josemalm32/bmw-cic-androidauto). Dark mode from the car's lights, GPS and the speech language are not there on this build.

## 2026.12.30

Based on the original's `milestone` branch at `11a51cf` (30 December 2026). The original's release 2026.12.19, published
later that day, has exactly the same files.

### Fixed

From [frvnzz](https://github.com/frvnzz/bmw-cic-mmi):

- CarPlay's picture goes when the radio stops it, and covers its page until the next one is drawn (`7793d1b`, `4b4eb84`, `b82b489`).
- No empty CarPlay page after coming back and leaving again (`8f80fad`).
- CarPlay stays when its page is back just after the picture went (`bb96211`).
- "Video input failed" shows again when `auxsrc` failed (`2b88890`).
- The microphone waits for the speech language from its first request on, and Connect works while the language is put back (`631875b`, `0bbdda2`, `e962456`).
- The installer can run again when CarPlay has never been loaded (`2c44712`).
- CIC messages over CarPlay do nothing on HmiMain B0909-500-0920E, where CarPlay was black with them (`297c3f4`).
- A long log line cannot write past its buffer (`b5dd6d5`).
- Choosing a phone during a call to another one cannot read outside the list (`f7a3905`).
- A saved pair record without a SystemBUID is dropped (`010e654`).
- A closed usbmux connection gives its buffer back (`a4a56f0`).
- `/feedback` and `/info` survive a failed allocation (`119e6c6`).
- `libcicplay.so` links with GCC 13 too (`39b2f1b`).

New in this fork:

- If the video helper (`cicaalive`) crashes or is killed while a new display start waits for it to close, the DSP is restarted before that start. The original covered only the helper's own "DSP stuck" exit. The idea is from frvnzz's `70d480a`.

### Added

From [frvnzz](https://github.com/frvnzz/bmw-cic-mmi):

- `mfl_mode` and `mfl_mode_hold` in `buttons.txt` give the steering wheel's MODE button CarPlay actions; both are off by default (`2248781`).
- A held MODE button or scroll wheel acts at 0.7 s, not when it is let go (`a1c6288`).
- `wifichannel.txt` sets the channel of the dongle's Wi-Fi, 36 or 149 (`621438a`).
- Support for HmiMain `CIC_L5 B1107-501-1123B` (Rolls-Royce), with dark mode and the speech language (`e7be917`, `fa8f0ac`, `37f61f0`).
- The install menu shows whether `SVS` and `MIC_OVER_MOST` are coded right (`d13e7a5`).
- Fuzz tests for the code that takes input from the phone (`b2c30f5`).

### Security

- Monocypher 4.0.3, for its fix of a timing leak in Ed25519 signing (frvnzz, `6747756`).
- The Bluetooth service reply parser stops at 8 nested levels (from [zedspeirs-main](https://github.com/zedspeirs-main/bmw-cic-mmi), part of `562b824`).

### Changed

- Clearer and corrected Russian texts (Max Val, [Smart-Zeppelin](https://github.com/Smart-Zeppelin/bmw-cic-mmi), `ad821f0`).
- The build runs from Windows PowerShell: it finds Git for Windows' bash (or `BASH_EXE`), uses the Python it was started with, passes no quotes to the QNX compiler (its old cygwin misreads them) and writes no Windows line ends to the stick.
- When the QNX compiler itself crashes on a file (seen with Monocypher on Windows 11), the build tries again and then builds that file with fewer optimisations.
- CarPlay and an Android Auto plugin on the same CIC, with nothing changed in the Android Auto plugin:
  - Connect after Android Auto was used since the CIC started opens a page that offers a restart. After it CarPlay connects by itself once. Auto-open stays away and never restarts anything.
  - Android Auto opened while CarPlay runs: CarPlay closes itself and offers the restart.
  - When CarPlay ends, the AUX input it plays over is set back, so Android Auto finds it as it expects.
  - Both can follow the ignition; before, the one loaded second could not.
  - A wireless start says so when Android Auto's Wireless setting holds the dongle.
- The on-screen install menu offers CarPlay only. It no longer installs, updates or uninstalls Android Auto, nor moves its logs, even when its files are on the stick.
- The version is 2026.12.30, so logs show which build is installed.
- READMEs: CarPlay only, in English only, with credits and what changes from the original.
- FAQ and README corrections: known limits, BimmerCode names, the TP-Link T600UB Nano, "Connecting" on wireless (frvnzz, `debc72f`, `851f95b`, `9dfda61`, `b72dda0`, `bb941d7`, `1e1f442`, `4178db2`).

### Left out, and why

- frvnzz `fix/svs-restore`: the original has since rewritten that code and covers both cases.
- frvnzz `fix/dsp-stuck-same-session`: the original has its own fix; the case it missed is fixed above.
- Smart-Zeppelin `advanced_localization`: the original has its own translation of the same pages.
- klappstuhlpy `cpl/phone-state-export`: nothing here uses it, and it changes what the car declares to the iPhone at every connection.
- zedspeirs-main: the rest is not for CarPlay, coordinates it with another plugin, or is a different version of things the original has since fixed (calling paired phones in turn, display requests). Its stricter Wi-Fi and USB checks are not included, because they could refuse working iPhones or dongles and have not been tried here. Its Hungarian texts may follow later.
