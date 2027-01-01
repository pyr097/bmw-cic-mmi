# cpl: CarPlay for the BMW CIC

CPPlugin and libcicplay: wired and wireless Apple CarPlay on the CIC HIGH head unit (QNX 6.3.2, SH4), with its
installer and the stick's settings. It is installed by its own USB stick.

## Getting the sources

```
git clone --recurse-submodules <this repo>      # or, after a plain clone: git submodule update --init --recursive
```

The build uses mbed TLS from `aa/third_party/mbedtls`, FAAD2, lwIP and Monocypher from `cpl/third_party/` (all git
submodules), the c64avc decoder from `com/c64avc/` and the RTL8821CU firmware from `com/wireless/realtek/`.

## What you need

- **QNX Momentics 6.3.0 SP3**, its SH4 GNU tools (`ntosh-gcc-3.3.5` ...): `QNX_HOST` / `QNX_TARGET` point at it.
- **TI C6000 code generation tools 7.4.24** (the last release for the plain C64x): `TI_CGT` points at it.
- Python 3.10+, and Pillow for `cpl/tools/make_oem_icon.py`.
- **Your own MFi certificate and key** (`certificate.p7b` and `identity.pk8`): `MFI_DIR` points at their folder.

## Building the stick

From the repository's root:

```bash
python3 cpl/tools/make_oem_icon.py --out /path/to/icons      # once: the CarPlay OEM exit icons
QNX_HOST=... QNX_TARGET=... TI_CGT=... DSP_BUILD=/path/to/dsp-build \
ICONS_DIR=/path/to/icons \
    python3 cpl/tools/build.py --out /path/to/out
```

The stick is `out/usb/` (copy its contents to the root of a FAT32 stick); `out/cic_cpl-<version>.zip` is the release
zip, and `out/cic_cpl-recovery.zip` is a stick that uninstalls CarPlay. Both show their progress on the CIC's screen
(`CPL/cplsplash`). `--no-blob` builds
without the DSP decoder blobs (the TI tools are then not needed).

### Building on Windows

Besides the tools above you need [Git for Windows](https://git-scm.com/download/win): the DSP decoder is built by a bash
script. Use short paths, as below: the old linker command gets long. In PowerShell, from the repository's root:

```powershell
$env:QNX_HOST   = "C:/QNX630/host/win32/x86"
$env:QNX_TARGET = "C:/QNX630/target/qnx6"
$env:TI_CGT     = "C:/c6000_7.4.24"
$env:DSP_BUILD  = "C:/cic/dsp"
$env:ICONS_DIR  = "C:/cic/icons"
$env:PYTHONUTF8 = "1"

py -3 -m pip install pillow
py -3 cpl/tools/make_oem_icon.py --out C:/cic/icons
py -3 cpl/tools/build.py --out C:/cic/out
```

The build looks for bash where Git for Windows installs it; `$env:BASH_EXE` names another one. It does not use a bare
`bash`, which on Windows can be WSL's.

## Supported HmiMain builds

| HmiMain build                             | Date       | DSP image | Status |
| ----------------------------------------- | ---------- | --------- | ------ |
| `CIC_L6_Release B1008-515-0831B` Build 5  | 2008/07/31 | 2021504   | ❌     |
| `CIC_L6_Release B1108-520-0835C` Build 5  | 2008/08/25 | 2021600   | ❌     |
| `CIC_L6_Release B0903-500-0846A` Build 43 | 2008/11/10 | 2021600   | ❌     |
| `CIC_L6_Release B0909-500-0920E` Build 84 | 2009/05/27 | 2026684   | 🟡     |
| `CIC_L6_Release B1003-500-0947B` Build 51 | 2009/11/13 | 2026684   | 🟡     |
| `CIC_L6_Release B1003-500-0947D` Build 53 | 2010/03/25 | 2026684   | 🟡     |
| `CIC_L6_1009 B1009-500-1019C` Build 91    | 2010/05/06 | 2356132   | 🟡     |
| `CIC_L6_1009 B1009-500-1023AJ` Build 100  | 2010/06/09 | 2356132   | 🟡     |
| `CIC_L6_1009 B1009-500-1023B` Build 103   | 2010/06/14 | 2362232   | 🟡     |
| `CIC_L6_1009 B1009-500-1023BJ` Build 106  | 2010/07/01 | 2356132   | 🟡     |
| `CIC_L6_1009 B1009-500-1023C` Build 107   | 2010/07/01 | 2362340   | 🟡     |
| `CIC_L6_1103 B1103-500-1048A` Build 43    | 2010/11/26 | 2363004   | 🟡     |
| `CIC_L6_1103 B1103-500-1049A` Build 44    | 2010/12/03 | 2363004   | 🟡     |
| `CIC_L6_1107 B1107-501-1121A` Build 11    | 2011/05/20 | 2363004   | ✅     |
| `CIC_L6_1107 B1107-501-1123B` Build 14    | 2011/06/06 | 2363004   | ✅     |
| `CIC_L6_1107 B1107-501-1123C` Build 15    | 2011/07/12 | 2363004   | 🟢     |
| `CIC_L6_1107 B1107-501-1123G` Build 21    | 2011/08/12 | not known | 🟢     |
| `CIC_L6_1107 B1107-501-1123I` Build 23    | 2011/08/31 | 2363004   | ✅     |
| `CIC_L6_1107 B1107-501-1123L` Build 32    | 2011/10/21 | 2363004   | ✅     |
| `CIC_L6_1107 B1107-501-1123O` Build 38    | 2011/11/25 | 2363004   | ✅     |
| `CIC_L6_1107 B1107-501-1123Q` Build 41    | 2012/01/12 | 2363004   | ✅     |
| `CIC_L6_1107 B1107-501-1123S` Build 46    | 2012/04/05 | 2363004   | ✅     |
| `CIC_L6_1203 B1203-490-1135A` Build 68    | 2011/08/31 | 2363004   | 🟢     |
| `CIC_L6_1203 B1203-490-1143A` Build 72    | 2011/10/21 | 2363004   | 🟢     |
| `CIC_L6_1203 B1203-490-1203A` Build 100   | 2012/01/12 | 2363004   | 🟢     |
| `CIC_L6_1203 B1203-490-1215A` Build 105   | 2012/04/05 | 2363004   | 🟢     |
| `CIC_L5_1107 B1107-501-1121A` Build 12    | 2011/05/20 | 2363004   | 🟢     |
| `CIC_L5_1107 B1107-501-1123B` Build 13    | 2011/06/06 | 2363004   | 🟢     |
| `CIC_L5_1107 B1107-501-1123R` Build 43    | 2012/02/09 | 2363004   | 🟢     |
| `CIC_L5_1203 B1203-490-1203A` Build 75    | 2012/01/12 | 2363004   | 🟢     |
| `CIC_L5_1203 B1203-490-1207A` Build 77    | 2012/02/09 | 2363004   | 🟢     |

✅ supported, tested in a car · 🟢 supported, not tested in a car · 🟡 supported, not recommended · ❌ not supported:
update the CIC's software to a supported build first

🟡 builds (up to B1103) have the older USB host driver, which cannot reset the USB controller itself. When the USB
link to the iPhone hangs, CarPlay can stay down until the CIC is restarted (hold the volume knob until it restarts).
From B1107 on, the driver resets the controller and CarPlay comes back after the hang. On a 🟡 build, update the CIC's
software to a B1107 or later build if you can.

If your HmiMain or DSP image is not listed:

1. Copy the CIC's flash to a stick. The stick built here cannot do that: use the install stick from the
   [original project's releases](https://github.com/wdijahah/bmw-cic-mmi/releases), choose only **Extract FS0** in its menu, then **Close**. It changes nothing on the
   CIC and writes `CICVER/fs0.img` (raw copy of `/dev/fs0`) and the CIC's version files to `CICVER/` on the stick.
2. On a PC, extract `HmiMain` and `dvd_dm642.bin` from the dump:

   ```bash
   python3 cpl/tools/extract_fs0.py CICVER/fs0.img
   ```

3. Open an issue with `HmiMain`, `dvd_dm642.bin`, `CICVER/L6Version.txt`, that stick's `INSTMENU.TXT`, and your `plugin.log`. Do not share `fs0.img` itself:
   it contains private vehicle and owner data.

## Wireless

Wireless CarPlay needs a USB Wi-Fi + Bluetooth dongle with the Realtek **RTL8821CU** chip. The ones people have tried, collected
by frvnzz:

| Dongle | Chip | Works |
| --- | --- | --- |
| TP-Link Archer T2UB Nano | RTL8821CU | yes |
| TP-Link Archer T600UB Nano | RTL8821CU | yes |
| 2Plug BWA-260 | RTL8821CU | yes |
| OT-WUA950NM | RTL8821CU | yes |
| Gembird WNP-UA-018 | RTL8821CU | yes. It starts as a CD drive, so Connect can take a minute or two |
| TP-Link Archer TX10UB Nano | RTL8851BU | no, another chip |
| TP-Link Archer T2U Nano | RTL8811AU | no, it has no Bluetooth |
| Cudy WU650 | RTL8811CU | no, it has no Bluetooth |

Other RTL8821CU dongles are only recognised with one of Realtek's own USB IDs (`0bda:c820` and a few more, see
`is_rtl8821cu()` in `src/cic/usb_rtl8821cu_qnx.c`). Dongles with other Realtek chips (RTL8811CU, RTL8812BU, RTL8188 and
so on) are not supported.

Pair an iPhone under **Apple CarPlay → Phones → Add a phone**. The CIC then shows the code to compare with the iPhone's:

![Bluetooth pairing page: does the iPhone show the code below? Code: 123 456. Yes, pair or No](../docs/images/pairing.png)

The dongle's Wi-Fi is on channel 36 (5 GHz). Some phones do not see that channel (seen so far with an iPhone in
Indonesia): it pairs over Bluetooth, then stays at "Connecting", and the dongle's Wi-Fi is not in the iPhone's list
while the CIC connects. Then put a file `wifichannel.txt` with `149` in `CPLSET/` on the stick and install again (`36`
changes it back). Only use a channel that is allowed where you drive.

## Button remapping (`CPLSET/buttons.txt`)

See [`CPLSET/buttons.txt`](stick/CPLSET/buttons.txt) on the USB stick. Defaults:

- **iDrive controller** (active while CarPlay is on screen and not under camera/PDC): `menu` (default `home`), `option` (`cic_home`), `media` / `cd` (`now_playing`), `radio` (`stock`), `tel` (`phone`), `nav` (`maps`), `back` (`back`), `knob` (turned: `knob`), `knob_press` (`select`), `tilt_up` / `tilt_down` / `tilt_left` / `tilt_right` (`pan`).
- **Steering wheel / center stack**: `mfl_voice` / `ptt` (`siri`), `mfl_tel` (`call`), `mfl_skip` (`skip`), `panel_skip` (`skip`), and on F-series wheels `mfl_wheel` / `wheel` (scroll wheel turned: `skip`, one track a flick), `mfl_wheel_press` / `wheel_press` (short push: `play_pause`), `mfl_wheel_hold` / `wheel_hold` (held for 0.7 s, sent while it is still held: `stock`, nothing), and the MODE button: `mfl_mode` (short press: `stock`) and `mfl_mode_hold` (held for 0.7 s, sent while it is still held: `stock`).
- **Two-way inputs** (`mfl_skip`, `panel_skip`, `mfl_wheel`, `knob`) take `skip`, `knob` (CarPlay's knob, to scroll through lists and icons) or `stock`. `mfl_wheel_inverted=1` (default `0`) turns the scroll wheel the other way round (`skip`: up = next, down = previous; `knob`: the knob turns the other way); `mfl_wheel_up` / `mfl_wheel_down` set on their own are not swapped. Each direction can also have a single action of its own: `mfl_skip_next`, `mfl_skip_prev`, `panel_skip_next`, `panel_skip_prev`, `mfl_wheel_up`, `mfl_wheel_down`, `knob_left`, `knob_right`.
- **Single actions**: `stock` (pass through to CIC; nothing at all for `back`, `knob`, `knob_press`, `tilt_*`, `mfl_wheel_hold`, for one direction of an input CarPlay uses and for the other half of MODE when CarPlay uses one), `home`, `back`, `select` (the knob's push), `knob_left` / `knob_right` (one step), `pan` (`tilt_*` only), `cic_home` (leave CarPlay to CIC Main Menu), `maps`, `now_playing`, `phone`, `music`, `siri`, `play_pause`, `play`, `pause`, `next`, `prev`, `call` (answer/end active call even when hidden, else CarPlay Phone), `call_only` (answer/end calls, else stock CIC), `call_accept`, `call_end`, `mute`.

The skip keys and the scroll wheel are CarPlay's alone while it can act on their actions (the car does not react to them then), and the car's otherwise: `skip` and the other media actions need CarPlay audio to be the source, `knob` and most others need CarPlay on screen.

The scroll wheel as the iDrive knob: `mfl_wheel=knob`, `mfl_wheel_press=select`, `mfl_wheel_hold=back`.

MODE as the track keys: `mfl_mode=next`, `mfl_mode_hold=prev`. While CarPlay takes MODE (with `next` or `prev`: while CarPlay audio is the source) it does not switch the source, and each press sends one action: `mfl_mode` when it is let go, or `mfl_mode_hold` after 0.7 s. On any other source MODE works as before.

If `CHmiApplicationManager` cannot be resolved at runtime, `menu` and any `cic_home` binding stay stock CIC so you cannot be stranded without a CIC Main Menu button.

While a call rings, `mfl_tel` or `mfl_voice` set to `call` or `call_only` accepts it with a short press and declines it
when held for 1.5 s. On the iDrive keys (`menu` to `nav`) both actions only accept it.

## Dark mode

**Apple CarPlay > Settings > Dark mode** sets when CarPlay is dark. The row shows the choice ("Dark mode: Never") and
opens a page of four BMW radio buttons, the chosen one marked. A choice applies at once; only in a session that began
with "Never" it applies from the next Connect. It is kept in `/mnt/hbdebug/cpl/dark.txt`, which the installer never
touches; if it cannot be written, the mark stays on the choice before.

- **Never** (default): CarPlay looks as it did without this setting.
- **With lights on**: while the dipped beam is on, also in daylight when it rains.
- **At night**: by the car's own day / night signal, which the CIC's map follows when its colours are automatic. A car that does not send it gets "With lights on".
- **Always**.

"With lights on" and "At night" need the car's signals. The line under the choices shows what the car says now.
They are read on every CIC version CarPlay supports except `B1107-501-1123G`; in a car they have been tested on `B1107-501-1123B`.

## Settings on the CIC (Settings button)

The CarPlay page has four buttons, Connect, Disconnect, Phones and **Settings**, then a blank line and the status line
("Waiting" while there is nothing else to say). Settings opens a page with three rows, each with BMW's own checkbox, and
the **Dark mode** row (see [Dark mode](#dark-mode)): pushing a checkbox row switches it on or off, and the page stays
open. Back goes to the CarPlay page:

| Row | File in `/mnt/hbdebug/cpl` | Takes effect |
| --- | --- | --- |
| Logging | `logs.on` (on) | `plugin.log` at once, the session's logs (`cicplay.log` and the rest) from the next Connect |
| Auto-open | `autostart.off` (off) | at once |
| CIC messages | `popups.on` (on) | the next time CarPlay is shown (see [below](#cic-messages-over-carplay)) |

The tick is how the setting really is: if its file cannot be written or removed, the setting and its tick stay as they
were and the line under the rows says "Not saved". If auto-open cannot run, its row says why: "Auto-open (crash)",
"(noHMI)", "(noUSB)" or "(pause)"; after a crash and while paused its tick is off. Everything else is set from the stick
([`CPLSET/`](#settings-on-the-stick-cplset)). A stick installed later also sets these three: `autostart.off` as the stick
has it, `logs.on` and `popups.on` only when the stick has them.

The page is a plain RHMI state. Its rows are `checkbox` components: `model` is a `raBoolModel` (the tick, sent with
`PluginApp::updateModel(unsigned, bool)`), `textModel` the text. HmiMain does not move the tick when a row is pushed, it
only shows the model. The blank line and the "Not saved" line are labels with property 2 (selectable) off, as in BMW's own
pages, so the knob passes over them. The page's title is its hmiState's `textModel`, so it can be translated, with the English title in
`text`. The texts and ticks come from libcicplay.so, which the Settings button loads as Connect does; should HmiMain lack
that `updateModel`, a row that is on has a `*` before its name.

## Settings on the stick (`CPLSET/`)

When CarPlay is installed or updated, the installer copies the files below
from the stick's `CPLSET/` to the CIC (`/mnt/hbdebug/cpl`). Any other file there is ignored unless `switches.list` names
it, and `switches.list` itself stays on the stick. `CPLINSTALL.TXT` lists each file copied as `SWITCH_SET` and each one
removed as `SWITCH_REMOVED`.

Most files are only ever copied: a stick without one leaves the CIC's copy as it is. `nosvs.on` and the files named in
`switches.list` (the stick names `maxfps.txt` and `autostart.off`) follow the stick both ways: one the stick does not
have is removed from the CIC, but not `nosvs.on` on a CIC without the voice control FSC (see its row).

| File | What it sets | No file on the CIC |
| --- | --- | --- |
| `buttons.txt` | the button mappings, see [Button remapping](#button-remapping-cplsetbuttonstxt) | the defaults there |
| `drive.txt` | `0` left-hand drive, `1` right-hand drive: the iPhone puts CarPlay's dock on the driver's side. The stick has none: a CIC without the file gets the side the car is coded for (`TYP_LENKUNG`; `CPLINSTALL.TXT`: `SWITCH_AUTO drive.txt`, or `DRIVE_SIDE_NOT_READ` and no file). Sticks up to 2026.12.31 had `0`, which an update keeps: if the dock is on the wrong side, put the file with the right number in `CPLSET/` once and install again | `0` |
| `name.txt` | the car's name as the iPhone shows it, and for wireless the dongle's Wi-Fi and Bluetooth name: the first line, 1 to 31 printable ASCII characters. The stick has `BMW` | `BMW CIC` |
| `maxfps.txt` | the most pictures per second the iPhone may send, 5 to 60. The stick has `25`; a lower number takes load off the CIC | `10` |
| `offdelay.txt` | the seconds from the car switched off to CarPlay's disconnect, 0 to 30, rounded down to a step of 5 | `5` |
| `wifichannel.txt` | the channel of the wireless dongle's Wi-Fi, `36` or `149`. Only needed if the iPhone does not see the dongle's Wi-Fi, see [Wireless](#wireless) | `36` |
| `logs.on` | **Logging**, see [Settings](#settings-on-the-cic-settings-button). The stick has one. Past 4 MB a log becomes `<name>.old`, in place of the one before, and a new one begins | off |
| `autostart.off` | **Auto-open** off, see [Settings](#settings-on-the-cic-settings-button). The stick has one, so Auto-open is off after installing; a stick without it turns Auto-open on | Auto-open on |
| `popups.on` | [CIC messages over CarPlay](#cic-messages-over-carplay) | off |
| `apnnav.on` | the experimental navigation prompts on Asian CICs, see [Troubleshooting](#troubleshooting) | off |
| `nosvs.on` | makes the CIC act as if its voice control FSC (`00170001.swt`) were there; the `SVS` coding is still needed. The installer creates it by itself on a CIC without that file (`CPLINSTALL.TXT`: `SVS_FSC_MISSING`, then `SWITCH_AUTO nosvs.on`, or `SWITCH_KEEP nosvs.on` when an empty one is there already) | off |
| `switches.list` | file names, one per line, that follow the stick both ways as above. Without it `maxfps.txt` and `autostart.off` are not copied at all | (stays on the stick) |

`name.txt`, `drive.txt`, `maxfps.txt`, `offdelay.txt`,
`wifichannel.txt` and `buttons.txt` are read at each Connect. A value the code does not take (outside its range, or a
name with other characters) counts as no file on the CIC; the installer copies it anyway. `dark.txt` ([Dark
mode](#dark-mode)) is set on the CIC only; the installer never touches it.

## CIC messages over CarPlay

Shows the CIC's own popups (Check Control messages, "Ignition switched on!", an incoming call) over CarPlay, which then
fills the whole screen. The CIC's split screen closes while CarPlay is shown and comes back afterwards. Off by default.

To turn it on, tick **CIC messages** in CarPlay's [Settings](#settings-on-the-cic-settings-button), or put an empty file
`popups.on` in `CPLSET/` on the stick before installing.

Where the plugin cannot take the CIC's own side panels away (an untried HmiMain build), and on HmiMain B0909-500-0920E,
where CarPlay was black with it, the switch does nothing: CarPlay runs as without it, and `plugin.log` says
`no popups over CarPlay`.

Some messages (the key warning, for example) close CarPlay's page and leave the CIC's own screen behind. CarPlay comes back
by itself once such a message is gone, with or without this setting, unless you went elsewhere in the meantime. This needs
an HmiMain whose message code the plugin knows. Checked on a PC against BMW's files, not in a car: B1107-501-1121A, 1123B,
1123L, 1123O, 1123R and 1123S, and B1203-490-1135A, 1143A, 1203A and 1207A. On other builds the plugin looks for itself:
`plugin.log` says `CIC messages: CarPlay comes back after one that closed it` with 0 where it works.

## Languages

The CarPlay page follows the language set on the CIC: the button labels, the status line and the Settings, "Dark mode"
and "Phones" pages with their titles are shown in English, German, French, Italian, Spanish, Dutch, Portuguese, Polish, Russian,
Simplified Chinese (mmi.language 11; any other language, including Traditional Chinese: English).
CPPlugin.so looks once a second, and when the page opens, at which language HmiMain shows its own menus in, so a
language that is known late or changed shows up while the page is open. It finds this through HmiMain's exported symbols
(`TextDatabaseSubsystem::m_pInstance` and the vtables of the objects behind it), not by address, and checks the objects'
classes before reading; the layout behind them was checked on B1107-501-1123S only. If it is not found,
CPPlugin.so uses the RHMI data model `mmi.language`, read like `vehicle.location` and asked for when the page opens, on
Connect and on Settings and its rows until the CIC has sent it once. Texts go to the CIC as UTF-16, so accents,
Polish letters and Chinese characters come out right (should HmiMain lack the functions for that, as Latin-1, with the Polish letters written without their accents).

The English texts are in `src/cic/cpl_messages.h`, their translations in `src/cic/cpl_i18n.h`. CPPlugin.so (NOR flash)
holds only the button labels and the idle status "Waiting"; every other text is translated by libcicplay.so, so a status
shown before libcicplay.so is loaded (for example "Corrupt Install") stays English. `plugin.log` is always English and
records both language numbers and every request, answer and page update.

## Phones

**Apple CarPlay > Phones** lists the phones paired for wireless CarPlay, in the order they are called: the main phone (if one is chosen), then the one used last, then the rest. Press a phone to connect it now, make it the main phone or remove it; "Add a phone" calls nobody until a new one has paired. A phone that is removed must also forget the car before it can pair again. The list is `/mnt/hbdebug/cpl/state/bt_bonds.txt`. By cable the phone that is plugged in is used.

## Next to an Android Auto plugin

What the user sees is in the [main README](../README.md#android-auto-and-carplay-together). CarPlay only looks at the other
plugin's files (`CPL_AA_*` in `src/cic/cpl_paths.h`) and changes none of them:

- `/dev/shmem/aap.runtime` is there once Android Auto has run since the CIC started. Its button hooks then stay in HmiMain
  until a restart, so Connect opens the **Restart** page, and Auto-open does not start CarPlay.
- When that file appears during a CarPlay session, CarPlay closes itself and opens the same page.
- **Restart now** leaves `start.once` (connect by itself once, also with Auto-open off) or, for Android Auto, `skip.once`
  (no Auto-open) in `/mnt/hbdebug/cpl`. The next start reads and removes it.
- With `aawifi`, `aawifi.on` and `/dev/shmem/aap.loaded` there, the Wi-Fi dongle is Android Auto's: a wireless Connect ends
  with "Turn off Wireless in Android Auto".
- At the end of a session `auxsrc aux1` puts the AUX input back, when Android Auto is installed.

## Troubleshooting

- **No call or Siri audio (voice connection refused):** open an issue with `CPLINSTALL.TXT` from the stick.
- **No CarPlay navigation prompts on an Asian CIC:** put
  an empty file `apnnav.on` in `CPLSET/` on the stick before installing, then restart the CIC. This is experimental and off
  by default. It changes the CIC's navigation program in RAM only, so turning it off and restarting undoes it.

## Licence

GPL-3.0 (`LICENSE`), except `src/dsp/` (cicaalive, dspload and cplsplash, AAPlugin's code with our changes: PolyForm
Noncommercial 1.0.0, `src/dsp/LICENSE.md`). The third-party components are in `../NOTICE`.

## References

- [DiPlay](https://github.com/shihabal3amri/DiPlay) (GPL-3.0): CarPlay for BYD Android head units. The AirPlay
  pairing (`src/airplay/ap_pairing.c`, `ap_crypto.c`), the timing channel (`ap_ntp.c`), the audio streams
  (`ap_audio.c`), the receiver identity (`ap_identity.c`) and the local authentication
  follow its implementation.
