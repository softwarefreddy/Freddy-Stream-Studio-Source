# Freddy Stream Studio — Windows audio routing setup

A practical reference for a six-channel streaming mixer using VB-Audio virtual cables and either a clean physical microphone, NVIDIA Broadcast or Voicemod. These are example choices: select your actual hardware, not somebody else's device IDs. The Windows Universal Mix is experimental; test on your computer before going live. Linux uses its own PipeWire/PulseAudio setup and does not need these Windows-specific drivers.

## 1. Install the prerequisites

- Windows 10/11 with the current Freddy Stream Studio Windows installer and supported audio hardware.
- Optional official virtual cables: [VB-Audio Cable](https://vb-audio.com/Cable/), [Cable A+B](https://shop.vb-audio.com/en/win-apps/12-vb-cable-ab.html), [Cable C+D](https://shop.vb-audio.com/en/win-apps/24-vb-cable-cd.html), and [Hi-Fi Cable & ASIO Bridge](https://shop.vb-audio.com/en/win-apps/19-hifi-cable-asio-bridge.html). Obtain and install these from VB-Audio separately, following the vendor's licensing and installation instructions. A/B/C/D and Hi-Fi are not included in Freddy's installer. Use official signed drivers; do not disable Windows security.
- Optional [NVIDIA Broadcast](https://www.nvidia.com/en-us/geforce/broadcasting/broadcast-app/) on compatible RTX hardware, or [Voicemod](https://www.voicemod.net/) for voice effects.
- Optional TikTok LIVE Studio or OBS Studio.

Restart Windows after any driver installation if requested. If using SteelSeries GG/Sonar instead of this dedicated VB-Audio routing workflow, launch GG and allow Sonar to finish starting before opening Freddy. Do not run two independent audio-routing engines or two copies of Freddy at once.

## 2. Configure Windows playback

Open Settings → System → Sound → Volume mixer. Keep the default Windows output on your real headphones or speakers while configuring. Assign each application where you want it to appear. An application may need to play audio before Windows lists it. Freddy's app groups control session volumes; assigning an app group does **not** itself move the Windows playback endpoint.

| Channel | App playback device in Windows | Freddy Routing recording input |
| --- | --- | --- |
| Game | CABLE-A Input (VB-Audio Virtual Cable A) | CABLE-A Output (VB-Audio Virtual Cable A) |
| Chat | CABLE-B Input (VB-Audio Virtual Cable B) | CABLE-B Output (VB-Audio Virtual Cable B) |
| Media | CABLE-C Input (VB-Audio Virtual Cable C) | CABLE-C Output (VB-Audio Virtual Cable C) |
| Aux | CABLE-D Input (VB-Audio Virtual Cable D) | CABLE-D Output (VB-Audio Virtual Cable D) |
| Mic | Physical or processed mic — see Section 3 | The exact recording microphone selected in Section 3 |
| Stream Mix | Reserved for the mix output, not other apps | **Hi-Fi Cable Input** (playback output); external streaming app captures **Hi-Fi Cable Output** |

The cable names are intentionally reversed between playback and recording: Windows sends audio into a cable's Input, and Freddy reads the matching Output. Use the regular A–D endpoints rather than the 16-channel variants. Do not route ordinary applications back into the Hi-Fi Stream Mix output; doing so bypasses Freddy or creates duplicate audio. Hi-Fi Cable is used here as a normal Windows endpoint; the separate ASIO Bridge is not required for this setup.

## 3. Choose one microphone workflow

### A. Direct microphone (simple)

Freddy → Routing & Outputs → Mic → your physical microphone, e.g. Microphone (USB Audio CODEC). This is the easiest way to test a clean signal without external processing.

### B. NVIDIA Broadcast (recommended for noise removal)

1. In NVIDIA Broadcast → Audio, choose the physical microphone (e.g. Microphone (USB Audio CODEC)).
2. Enable **Noise removal** under Microphone effects. Start with only this effect; leave other effects off until tested.
3. Check the Microphone output meter by speaking. Do not enable duplicate monitoring or route NVIDIA's speaker capture back into the same mix.
4. In Freddy → Routing & Outputs, select **Microphone (NVIDIA Broadcast)** under Mic.
5. Keep Freddy's mic effects bypassed initially. Add gentle processing only after the clean input is verified.

Example tested chain on one Windows PC: USB Audio CODEC → NVIDIA Broadcast (Noise removal ON) → Freddy Mic. The user reported improved clarity. This is not a guarantee of compatibility with every device.

### C. Voicemod (voice effects)

1. In Voicemod → Settings → Audio → Basic Mode, choose your physical microphone for Input and your real headphones for Output.
2. Keep **Hear Myself OFF** to avoid a second monitoring path. Choose Clean Mic or your desired voice effect. Start with Input volume near 100, adjusting so speech does not clip.
3. Under Advanced Settings, begin with a low/disabled Noise Gate. On the reference PC, a −6 dB gate cut out speech; lowering it to about −45 dB restored the Voicemod output meter. If syllables are cut off, temporarily turn Noise Gate off. Avoid stacking multiple aggressive gates/noise removers.
4. In Windows Volume mixer, make sure Voicemod is not muted. On the reference PC, its muted session caused the virtual recording mic to send silence despite the physical mic working; unmuting restored Freddy's routed mic meter.
5. In Freddy → Routing & Outputs, choose **Microphone (Voicemod Virtual Audio Device (WDM))**. Confirm that the pink Mic strip's ROUTE IN meter responds when speaking.

Optional combined workflow: physical microphone → NVIDIA Broadcast → Voicemod → Freddy, only if Voicemod lists NVIDIA's processed virtual microphone and both individual paths work. Configure NVIDIA input as the physical microphone, Voicemod input as NVIDIA Broadcast, and Freddy input as Voicemod. Do not make NVIDIA and Voicemod capture each other's outputs. This combined ordering has not been validated end to end here; choose the simpler independent workflows if you experience latency or choppy speech.

## 4. Arm Freddy routing

1. Open **Routing & Outputs** (or the Routing button in Audio Mixer).
2. Select **Universal Stream Mix**. Click **Stop / disconnect** before changing any active recording/playback device. Wait until the status says inactive, then scan recording and playback devices.
3. Map the recording inputs A–D and chosen Mic from Sections 2–3. Auto-map VB-Audio (fill blanks) may suggest standard cable inputs. Check each entry manually and keep your personal choices; do not use the Stream Mix cable as an input.
4. Set Personal headphones to your real headset (e.g. Headphones (Realtek USB Audio)), Personal speakers to your real speakers (e.g. USB soundbar), and Stream output to **Hi-Fi Cable Input (VB-Audio Hi-Fi Cable)**. Personal and Stream must use different endpoints.
5. Click **Start universal mix**, read the local capture notice, and confirm. All individual gates initially start OFF. No audio recordings are saved by the routing engine.
6. Pick Headphones or Speakers using the rocker. Test first with headphones. Enable Personal only for the desired listening channels. Enable Stream only for channels the audience should hear, and explicitly enable Stream Mix's **STREAM** master.
7. Set the faders and independent P gain/S gain controls. P gain changes personal listening, S gain changes audience mix; the channel main fader affects both. For a clean speaking test, start with Mic Personal OFF (or 30% P gain on headphones), Mic Stream OFF, and Mic FX bypassed. Speak and check the routed meter when a legitimate bus is enabled.
8. Use the separate **Voice Monitor** at the top for the selected endpoint's reading. In Universal Mix, the saved endpoint dropdown on the strip may still show a normal fader mapping; the active ROUTE IN source is set in Routing, not the saved dropdown. The personal/stream route meter is now correctly scaled in the latest update.

Optional: Routing has **Start saved Universal Mix when Freddy opens**, exact non-VB recording-source permission, and remember manually enabled Personal channels. These options are off by default on fresh installs, and the Stream gates stay off on automatic startup. Only approve the exact mic you intend to open; if you select another processed mic, review those permissions. This does not launch Freddy at Windows startup.

## 5. TikTok LIVE Studio / OBS

Use one combined Stream Mix, not multiple copies of each sound.

**TikTok LIVE Studio**
- Open Audio mixer → expand Microphone → Device settings. Select **Hi-Fi Cable Output (VB-Audio Hi-Fi Cable)** as the Microphone device.
- Set this mix to about 100%, not 500%. If the mix is stereo, turn off Convert to mono unless desired. Avoid additional aggressive mic noise processing on the combined music/voice mix; if available choose a processing mode appropriate for music or no processing and test. The exact labels may vary by version.
- Mute the separate Speaker / Desktop Audio capture and any duplicate microphone or captured-app sound that is already included in the Hi-Fi mix. Keep sources you intentionally send separately only if they are not duplicated in Freddy.
- Check TikTok's level meter while speaking and playing authorized test audio. Do not begin a live until levels are correct; if changing while live, expect a brief audio interruption and ask viewers to confirm levels.

**OBS Studio**
- Settings → Audio: disable duplicate global Desktop Audio and Mic/Aux devices that are already in the mix.
- Add Audio Input Capture → choose **Hi-Fi Cable Output (VB-Audio Hi-Fi Cable)**. Name it Freddy Stream Mix.
- In Advanced Audio Properties confirm the required streaming track is selected and monitoring is off unless there is a specifically planned separate monitor. Keep the input from clipping.
- Make a local test recording with your own voice and audio you have permission to use.

## 6. Target levels and troubleshooting

- Set the overall Stream Mix fader to a moderate level. Aim for speech peaks around −12 to −6 dBFS, with enough headroom for other sources; keep music noticeably lower than speech. Avoid 0 dBFS clipping.
- **Mic meter stays silent:** verify the processed mic output meter in its own app, the exact Freddy Routing Mic input, the personal/stream gates and the master. If Voicemod produces silence, check its Windows volume mixer session and noise gate, not just the physical mic. Do not unmute multiple unrelated monitoring apps.
- **Hearing yourself or feedback:** Mic Personal OFF, keep Mic Stream ON only when you intend to broadcast. Use headphones at low volume for private mic monitoring. Ensure Voicemod Hear Myself and Windows device Listen are off. Avoid multiple Freddy instances.
- **Buzzing, chopping or robotic sound:** use one mic-processing app at a time; temporarily bypass gates/effects. Compare direct hardware headphone output to the virtual-cable mix. Check that each involved recording/playback endpoint uses a mutually supported sample rate (48 kHz is a useful starting point, especially for Hi-Fi Cable; match both ends). Check physical input gain, USB connections and device enhancements. Do not change device formats mid-stream. Report exact endpoint names, route mode and whether the issue occurs with the standalone mic.
- **No audio in streaming app:** confirm Freddy Stream Mix shows nonzero signal, external app captures Hi-Fi Cable **Output**, source gate and Stream master enabled, and check app meter. Confirm no accidentally muted source. Do not select Hi-Fi Cable **Input** as a recording device.
- **Soundboard silent:** add locally authorized audio files using Freddy Sound Library and choose a working output; check whether that output is routed to the desired bus.
- **Cannot choose input:** stop/disconnect the active Universal Mix before changing Routing inputs; the normal saved fader selector is separate. Wait for device teardown before restarting.
- **Need to switch outputs:** use Headphones/Speakers rocker after both distinct endpoints have been saved. Verify actual selection, rather than changing Windows defaults.
- **Sonar conflicts:** use the dedicated VB-Audio route without Sonar, or choose the Studio's supported Sonar workflow and launch GG first. Do not mix routing systems.

## 7. Optional visual preset

The separate Ion Blue visual preset JSON contains only theme, RGB/pixel animation and pad colours. It is not a device or audio-routing backup and does not configure Windows, VB-Audio or microphones. Import it using the visual preset feature in Freddy if supported by your build; otherwise select Ion Blue and Ripple • Ocean manually. Preserve an existing profile before changing your visual settings.

## 8. Downloads, support and status

- [Freddy Software website](https://freddysoftware.com/)
- [GitHub downloads and release notes](https://github.com/softwarefreddy/softwarefreddy/releases)
- [Freddy Stream Studio source and documentation](https://github.com/softwarefreddy/Freddy-Stream-Studio-Source)
- [YouTube tutorials](https://youtube.com/@FreddySoftware)
- [Support on Ko-fi](https://ko-fi.com/freddyai)

The experimental Windows and Linux builds have been tested by the project owner and package integrity/UI tests passed. Hardware, third-party driver versions and streaming apps vary. The Windows executables are unsigned; do not assume a signature or guaranteed complete native coverage. Do not share personal profiles, credentials, remote pairing codes, recordings or private device identifiers in bug reports.
