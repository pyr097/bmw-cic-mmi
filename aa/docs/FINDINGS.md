# Findings of the contributors

Data taken in the car and from the firmware by the people who contributed to the project (the Z4 E89 tester, Cars Done with
the E60 LCI, the F30 port, the E9x LCI with C16A). The commit is in square brackets. The sections marked *(PR #4)* are in the
branch `contrib-z4-patches`, not merged into `main` yet.

## 1. GPS / position of the CIC → phone  [96327af] *(PR #4)*
- The CIC computes its position by dead reckoning (wheel speed + gyroscope): stable in tunnels and car parks where the
  phone's GPS fails.
- It comes through RHMI: in `AAPlugin.xml` → `<raDataRequestModel id="230" modelType="vehicle.location"/>`
  (provider `CLocationProvider` in HmiMain 9283417A).
- Other models available in the same list: `vehicle.speed`, `vehicle.acceleration`, `vehicle.mileage_in_km`,
  `vehicle.tankrange`, `mmi.units`.
- The handler is registered in create; `activateDataUpdate` on Connect (like the Today/PIM apps).
- Value: wide string `"lat,lon"` in CIC units (2^32 = 360°), ~1 Hz. `"0,0"` after a start = ignore.
- Symbols by dlsym: `PluginApp::addDataUpdateHandler/activateDataUpdate`, `Parcel::readWString`,
  `BasicString<unsigned short>`; if a single one is missing the function is turned off.
- libcicaa: announces the LOCATION sensor (1); input `CICAA_IN_LOCATION (9)` → SensorEvent LocationData
  {ts, lat_e7, lon_e7, accuracy 10 m}, only while video is active. Conversion: `e7 = (raw * 1.8e9) >> 31`.

## 2. Skip keys on the steering wheel / panel → phone  [80580c9] *(PR #4)*
- HmiMain exports proxy classes for keys by name. Vtable entry 8 (handler) is patched in
  `CPxyControlElementsMFL::CSearchSwitch1` (steering wheel) and `CPxyCECenterStack::CPushButtonSkip` (|<< >>| panel).
- Only one word of the writable vtable changes (no code). The original is called first.
- State by getter: 1/2 pressed, 0 released, each state arrives twice. Steering wheel 1 = next, panel 1 = previous.
- KEYCODE_MEDIA_NEXT (87)/PREVIOUS (88) is sent. Hook on Connect (not in create → no boot loop), checked against 12 bytes of
  the getter; `aap_destroy()` restores it.

## 3. DM642 DSP (dvd_dm642.bin) *(PR #4)*
- Basis: see [ARCHITECTURE.md](ARCHITECTURE.md#reverse-engineering-notes-on-the-dsp).
- **1 MiB ring** of the elementary stream [7124786]: a NAL that crosses the wrap is decoded wrongly (freeze/artefacts,
  AVP_EVENT_ERROR every 1-2 min). Fix: if a frame ends in the last 60 KB, add a filler NAL (type 12) that goes 4 KB past the
  limit. Padding exactly to the limit was NOT enough.
- **Skip counter after a late frame** [5820c50]: third patch at file 0x09ba68 / DSP 0x81f1bd34: `stw A0,*A3` (0x000c0275) → NOP
  with the parallel bit (0x00000001). AA only sends frames when the picture changes → it used to freeze (logs "skip frame"
  with 39).
- **Clock drift** [55e0b25]: the DSP shows at its own clock, the phone delivers faster → +~1 ms/s of delay (≈1 s, freeze at
  ~20 min). Shifting the PTS does not help. Solution: vlead 50 ms (150/300 worse), a single "fresh start" at 2.5 s, a watchdog
  with DSP message 0xe7 type 1 (PTS on screen at offset 20, 45 kHz): if >350 ms for 2 s → resync (at most every 30 s); the IDR
  is requested when the DSP has emptied its queue. Result ~190 ms, never >~350 ms.
- After a DSP error: new DSP session [07f8f04].

## 4. Geometry / resolution
- 720 px = the largest width the DM642's DVD decoder puts out (800 → 80 columns missing; the full 800 needs more DSP
  patches → line noise) [b1ecf77].
- Z4 *(PR #4)*: stream 800x480, margins w80/h120 → AA area 720x360 top left; geometry (0,0,720,360) → (256,0,960,480) (4:3
  scale for a 1280x480 screen).
- **Geometry hold**: after StartVideo the DVD service resets the rectangles to its PAL window (several times); the plugin
  applies them again every tick (~250 ms). Fade-in: alpha 0 until 4 stable ticks (at most 12 / ~3 s).
- E60 LCI [a4543f8]: the scaler accepts up to ~600 px of width. Full screen without distortion:
  `video.txt` = `200 256 96` (600x224 area), `geom.txt` = `100 128 600 224 0 0 1280 480`.
  `video.txt` = `margin_w margin_h [dpi]` (default 160 160 140). `driver.txt` = `right` for RHD.

## 5. Supported HmiMain firmware (profiles)
- 9283417A (C1A, E9x) – base addresses of the code.
- Rev 58135 `B1107-501-1121A Build 11` (E60, CI63F1 9273157A / ZB 9273159): text −0x120..−0xfe4 per region, data/vtables
  −0x116c [3e34983].
- Rev 76617 `CIC_L6_1107 B1107-501-1123S Build 46` (F30): text +0xa0/+0xbc/+0x3fc/+0x408 per region, data/vtables +0x7dc;
  54 addresses, 2 SigFix [ef34a1b, d210413].
- C16A `CIC_L6_1103_Release B1103-500-1048A Build 43`, Rev 50823 (E9x LCI, SHA256 `0195a336…`): another software version, not
  just a shift: text −0x6d64..−0x295d8 in blocks, data/vtables −0x406dc..−0x40c70; 58 addresses, 3 SigFix (2 for literals, 1
  for the role function `0x08d6ebbc`, whose code is different). Mapped by hand: `hmi_profile.py` does not find the changed
  function. Tested in the car with the 1.0 binary patched with these addresses; the addresses of the skip keys and the build
  from source are not tested.
- Unknown firmware → touches nothing ("HmiMain distinto", the plugin's text for a different HmiMain).
- **How to get HmiMain**: it is not a file on the CIC; it is in the 2nd boot image (`memifs2 -o 0x00740000` in
  `/etc/starter.cfg`). Raw copy, read only: `cp /dev/fs0 /fs/usb0/fs0.img` (NEVER write to /dev/fs0*). Then
  `tools/hmi_profile.py --extract fs0.img HmiMain` and `tools/hmi_profile.py HmiMain --name ...` (47 fingerprints, checks the
  vtables by C++ type name).
- Alternative HmiMains run from `/mnt/hbuser` (`-ro=/mnt/hbuser/f30/ro`) and only read the manifests of their own
  `ro/Plugins` → the installer copies there too [85c39d2].

## 6. Audio / session *(PR #4)*
- **BT Audio** by default: media channel ch4 is not announced → music over A2DP; connection C4 is released after the video is
  shown. AA Audio uses 0xC4 (IBA audio) outside the source management, with a narrow volume window; there is no other
  connection label for DSP audio without a disc [bafabeb].
- No NIGHT_DATA sensor (it forced "day"); waits 30 s for the phone (not 120) [c7706d3].
- Loss of focus (MENU, PDC, OPTION) → the video resumes by itself; `live_video_ready()` only waits for SPS/PPS; cicaalive's
  IDR request is answered in `input_drain()` (<100 ms) [c922f44].

## 7. Microphone, AA voice and voice key (E9x LCI, software C16A)
Nothing in this section is implemented in the code of this repository. It is data from an E9x LCI with software C16A, tested in
the car with a separate module loaded into HmiMain (built outside this repository with GCC for SH4). The addresses marked
*C16A* are of that HmiMain (`B1103-500-1048A Build 43`); the others are the ones of 9283417A that the plugin already uses.

### io-audio devices
- Capture 0 `FACBMIC` (`/dev/snd/FACBMIC`): the car's microphone, 4 voices; the speech is in **voice 2** (configuration of BMW's
  speech recognition: `Inp_1 = PAL,FACBMIC,2,…`). Without an active voice audio connection it only gives zeros.
- Playback 1 `FABSDS`: output of the prompts of BMW's voice dialogue (`AmxPrompting_1`).

### Audio connection 0x31
- The same call the plugin uses to ask for `0xC4` (`0x08b9d308` on `cm+0x6c8`; release: `0x08b9d460` on `cm+0x760`) with id
  **`0x31`** connects the microphone to FACBMIC and makes FABSDS audible. It is the connection BMW's voice control asks for
  (`CSpeechActivationFilter::onISpeechDialogStatus`, together with `0x2C`, which was not looked into).
- `0x31` pushes `0xC4` out: the music goes quiet, as with BMW's voice control.
- Asked for right after `0xC4` while the picture starts → `0xC4` is rejected and there is no picture. Ask for it only when the
  phone opens the microphone.
- When `0x31` is released, `0xC4` does **not** come back by itself: ask for it again.
- With `0x31` active, BMW's voice service (`scp`) opens FACBMIC; whoever opens it first keeps the audio. Solution: open the
  capture when the AA picture is shown, and keep it open.
- The calls go on the HMI thread only, through the ProcUnit executor (like the IBA steps). `PluginApp::post()` from the
  thread of the AA session hung the HMI.

### Microphone: channel 7 of the AA protocol
1. The Assistant opens → channel 0 `VOICE_SESSION_REQUEST` (0x0011).
2. Channel 7 `0x8005` with open = 1 (field 1) and max_unacked = 2 (field 4) → answer `0x8006` with `08 00 10 00` (session 0,
   status 0 = OK; status 1 = rejected).
3. Every 32 ms send a `0x0000`: 8 bytes of timestamp (µs, big endian) + 1024 bytes of PCM (16 kHz, mono, S16LE). The phone
   confirms each packet with `0x8004`.
4. Channel 7 `0x8005` with open = 0 → end. The Assistant's answer arrives on channel 5.
- Capture used: `snd_pcm_open(card 0, dev 0, capture)`, 16 kHz, 4 voices, S16LE, fragment 2048; of each frame only voice 2 is
  sent.

### AA voice (channel 5): the Assistant's answers
- With the DSP in AAC mode `cicaalive` only passes it channel 4, so channel 5 is never heard (issue #12, point 2).
- Playing it on FABSDS while `0x31` is active works: `snd_pcm_open(card 0, dev 1, playback)`, 16 kHz mono S16LE, fragment 1024,
  at most 12 fragments, reading channel 1 of `/cicaa_audio`.
- Channel 5 arrives faster than real time and with AV start/stop per sentence. It needed: a prebuffer of 0.35 s; stopping not
  at the AV stop but once everything has been played (and `playback_drain` before closing); keeping `0x31` for some 4 s after
  the microphone closes, so that the answer does not wait for the change of connection; keeping the read position between
  sentences, so that old speech is not repeated.
- The navigation prompts use the same channel; they were not tested on their own.

### Voice key on the steering wheel (PTT) → Assistant
- Proxy `CPxyControlElementsMFL::CPTTButton1` (symbol `_ZTVN22CPxyControlElementsMFL11CPTTButton1E`); the handler is at symbol
  + 32, the same entry as for the skip keys of section 2. *C16A*: vtable `0x091cc9c8`, handler `0x08b7b4e8`.
- Calling the original first does not work here: it would start BMW's voice control. For a status message
  (`*(u8*)(msg+8) == 12`) the same is done as in the handler, `valid(this,0)` → `decode(msg, this+124, 3)` → `valid(this,1)`,
  but **without** telling the listeners (`notify(this+80, this)` and `notify(this+112, this)`). Value at `this+124`: 1 =
  pressed, 0 = released. *C16A*: valid `0x08cf17c0`, notify `0x08b2e528`, decode `0x08b7ba78`.
- Each press reaches **3 instances** of the proxy: send the key only on the first change of the value.
- KEYCODE_SEARCH (84), down and up in a row, opens the Assistant. Only while the AA picture is visible; otherwise the original
  handler is called and BMW's voice control works as always.

### Not solved
- Volume button (push): it reaches no proxy of the HMI (24 proxies probed with the AA picture visible), so it cannot be used as
  play/pause. The audio system does the mute without going through the HMI.
- PDC: `sensors.PDCStatus` and `driving.gear` register as `raDataRequestModel`, but no data ever arrives; over CDS
  (`cdsAddPropertyChangedEventHandler`, `cdsGetPropertyAsync`) nothing answers a local plugin either.
