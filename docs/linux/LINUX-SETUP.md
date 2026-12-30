# Freddy Stream Studio — Linux setup and configuration guide

Freddy Stream Studio is designed to help creators control separate audio sources from one desktop application. This guide covers the official Version 1 Linux release and its native audio routing; Windows device drivers and Windows-only integrations are not required or supported by these instructions.

**The screenshots are captures of the actual running Linux Qt application**, not mockups. They were taken at 1920 × 1080 with an isolated configuration and no attached audio hardware. The mixer controls example uses manually adjusted local soundboard-bank faders. The displayed N/A levels, empty audio-session lists and unavailable devices are genuine: no audio or meter values were invented. The resource screen shows measurements from the isolated test computer, not an estimate of your PC's performance. Actual Linux Mint routing and meter operation were confirmed on an earlier build by the owner; the current installer and UI were exercised with verified packages and controlled native-audio fixtures. Physical PulseAudio/PipeWire devices, MIDI hardware, and phone/browser operation should still be tested on your equipment.

![Freddy Stream Studio Linux mixer controls](screenshots/linux-mixer-controls.png)

## Contents

1. [Requirements and installation](#1-requirements-and-installation)
2. [Understand the signal path](#2-understand-the-signal-path)
3. [Set up the native Linux audio devices](#3-set-up-the-native-linux-audio-devices)
4. [Map and route individual applications](#4-map-and-route-individual-applications)
5. [Personal and Stream controls](#5-personal-and-stream-controls)
6. [Microphone, feedback and effects](#6-microphone-feedback-and-effects)
7. [OBS or another recording application](#7-obs-or-another-recording-application)
8. [Soundboard, MIDI, RGB and visual effects](#8-soundboard-midi-rgb-and-visual-effects)
9. [Optional phone remote](#9-optional-phone-remote)
10. [Profiles, backups and updates](#10-profiles-backups-and-updates)
11. [Troubleshooting and support](#11-troubleshooting-and-support)

## 1. Requirements and installation

- Use a 64-bit Intel/AMD (amd64/x86_64) graphical Linux desktop. Linux Mint 21/22, Ubuntu 22.04/24.04 and Debian 12/13 are target environments; each distribution and hardware combination is not independently certified.
- A compatible system Python (3.10–3.13), Python virtual environment support and standard Qt, ALSA and desktop libraries are needed. The Debian package lists its dependencies. The app creates a separate per-user runtime during first launch, not a replacement for your system Python.
- For a simple mixer/soundboard, 4 GB RAM is a reasonable starting point; 8 GB or more helps if you also run streaming software, browsers or voice features. Allow at least 1 GB for first-run dependencies, more for sounds and optional voice models. A dedicated graphics card is not required for mixing.
- A local user-session PulseAudio or PipeWire-Pulse server and working audio hardware are necessary for native routing. Studio uses its existing compatible Linux audio service and does not install a kernel driver. Do **not** install Windows virtual cable or Sonar drivers on Linux.
- An Internet connection is needed for first-time dependency downloads and when checking for updates. Core native mixing is local after setup. Linux Mint, Ubuntu and Debian normally provide PulseAudio-compatible audio services, but configuration varies.
- A 1920 × 1080 display is recommended; the interface supports smaller windows using scroll areas, a collapsible mixer dashboard and the collapsible effects rack.

### Standalone Studio

Go to [official Freddy Software releases](https://github.com/softwarefreddy/softwarefreddy/releases) and choose the Linux Studio `.deb` listed for the desired release. The standard release filename is `Freddy-Stream-Studio.deb`. Compare the download against its published SHA-256 checksum before opening it.

1. Close any existing Freddy Stream Studio window.
2. Open the downloaded DEB in your distribution's graphical package installer. Alternatively, from the directory holding the file, run:

   ```bash
   sha256sum Freddy-Stream-Studio.deb
   sudo apt install ./Freddy-Stream-Studio.deb
   ```

   Compare the first command's output with the exact independently published checksum. APT may ask for your operating-system administrator password to install system dependencies.
3. Launch **Freddy Stream Studio** from the desktop applications menu as your normal user. Do not run the mixer as root.
4. If prompted, permit the initial dependency setup. Wait until it finishes.
5. The first launch can display local soundboard bank assignments rather than OS audio endpoints; this is normal until native routing is configured.

### Complete installer

Download the matching `Freddy-Complete-Installer-Linux.deb` from the same official release. After checking its SHA-256, install it with your graphical package manager or:

```bash
sudo apt install ./Freddy-Complete-Installer-Linux.deb
```

Open **Freddy AI + Stream Studio Complete Installer** from the desktop menu. Choose which product(s) to install, repair or remove and review the package-manager prompt. Installing the manager itself does not silently start or install both applications. Freddy AI is a separate program and need not be running for ordinary Studio mixing.

## 2. Understand the signal path

The six default channels are:

| Channel | Intended role |
| --- | --- |
| Game | Games and other gameplay audio |
| Chat | Voice chat or conversations |
| Media | Music, video, or browser audio |
| Aux | Soundboard, assistant audio, other playback |
| Stream Mix | Combined broadcast/recording output; not a playback device to feed back into itself |
| Mic | Optional explicitly selected physical microphone |

Native routing uses independent links for listening and broadcasting:

```text
Playing app → Freddy Game / Chat / Media / Aux
                        ├─ Personal ON → selected physical headphones/speakers
                        └─ Stream ON   → Freddy Stream Mix → capture in OBS
Optional physical mic → Freddy Mic bus
                        └─ Stream ON   → Freddy Stream Mix (when explicitly included)
```

The Stream Mix master suspends/runs the selected Stream branches. It does not change Personal listening. **Personal and Stream OFF/ON control destination links, not merely global volume.** A stream gate off does not automatically disable an unrelated OBS source or Windows-style mute. Never send the broadcast mix back into its own audio source.

## 3. Set up the native Linux audio devices

![Application Mixer](screenshots/linux-application-mixer.png)

Before doing this, stop any broadcast or recording and use headphones with a low physical listening volume.

1. Open your Linux desktop **Sound** settings. Under Output, select your genuine physical headset or speakers. Under Input, select your physical microphone if one exists. If your device only supports output, leave microphone inclusion off; for a Bluetooth headset, an input-capable profile may be needed.
2. Test the physical playback device using normal Linux Sound settings, before starting Freddy routing. If the OS cannot hear the device, Freddy cannot repair that hardware.
3. Open **Application Mixer** in Studio (or **Audio Mixer → Linux audio setup**).
4. Click **Refresh devices**. Choose an exact connected physical playback output. Do not choose Freddy Stream Mix as a physical output.
5. Leave **Include selected physical microphone in stream** unchecked for your first test. Merely selecting a mic does not enable it.
6. Click **SETUP FREDDY AUDIO**, review the prompt and confirm. Six virtual sinks are created in the existing audio session. Freddy verifies the selected endpoints and owned links.
7. Wait for six of six virtual devices and verified routing readiness. On a clean configuration, individual Personal and Stream gates begin OFF; link counts may be zero and that is intentional. If you have saved previous destination choices, setup can restore those choices, so review them before confirming and hold the Stream master off while testing.
8. Linux policy may automatically choose a newly created device as default. During confirmed setup Freddy checks this and restores the exact original available default if Linux auto-selected a verified new Freddy device; unrelated user-chosen settings are not overridden. If a device disappears, stop and reselect in Linux Sound first.
9. Return to **Audio Mixer**. Click **Refresh devices**, then **Quick Map Freddy channels**. Review and confirm the mapping of the six faders to Game, Chat, Media, Aux, Stream Mix and Mic output endpoints.
10. The fader dropdowns should now identify actual Freddy outputs instead of local Pad rows. Mapping itself does not alter volume, mute or recording consent.

For advanced device-only setup, **Application Mixer → Advanced setup options → Create six devices (advanced)** creates virtual devices without playback, Stream or microphone links. You still need deliberate routing setup to hear or broadcast audio.

## 4. Map and route individual applications

![Audio Mixer](screenshots/linux-audio-mixer.png)

1. Keep Stream master and individual Stream gates off during initial configuration.
2. Play ordinary test audio in the application you want to assign.
3. In **Audio Mixer**, look for the active unassigned app tile in the bottom tray. Drag its chip to the desired Game, Chat, Media or Aux fader. You can drop on the strip itself or its source area.
4. Alternatively, use **Application Mixer** and drag the playback card into one of its four destination lanes. Use the **Playing application** dropdown and **Route selected application** for a manual assignment.
5. Freddy changes the real native sink input only after verifying the exact current application stream and destination. The card updates after Linux confirms the move; the OS default device is not changed.
6. Verify the new endpoint in the channel. Enable **Personal** for that channel, and listen at a comfortable level. Repeat separately for the other apps.
7. A restarted browser, game or application may create a new stream; start its audio again and reassign if needed.

The main mixer displays known active playback sessions only: server-reported uncorked, unmuted and nonzero-volume streams. This is **not an individual app peak meter**. An active uncorked source can still contain silence. Paused, muted, zero-volume, ended or unverified sessions are not shown in the main area. All detected streams remain accessible via Application Mixer and a channel's **View all** / application drawer.

Use the drawer for exact per-application volume and mute where its stream identity and scope are verified. A source slider affects that playback stream, not the entire channel fader. Choose **Output** endpoints for playback volume/mute, not input monitors (which control capture instead).

### Automatic app move modes

Click **Advanced routing settings** to see the current mode.

- **AUTO OFF-AIR** is the default on fresh configurations: a deliberate off-air drop directly requests a verified native application move, without a routine confirmation.
- **AUTO OFF** preserves the user's explicit opt-out and asks for confirmation of ordinary off-air moves.
- **AUTO LIVE** requires explicit session-only opt-in for deliberate moves into currently live Stream destinations. Inclusion of a source not already confirmed to be on-air always requires a new warning/confirmation.

There are no background/startup application moves. If a device, stream or gate changes between selection and completion, Freddy refuses the stale or ambiguous action. Do not change the Stream gates to work around an unverified route.

## 5. Personal and Stream controls

![Routing and Outputs dialog](screenshots/linux-routing-and-outputs.png)

### Your listening mix

After native mapping:

1. On Game, turn **PERSONAL ON**; leave STREAM OFF. Play a test sound and adjust the Personal gain gently.
2. Repeat for Chat, Media and Aux individually.
3. The main fader controls its selected actual output. The per-destination Personal/Stream gain controls are distinct when the corresponding links exist. When a disabled branch is recreated it begins at the audio server's normal default branch volume, so recheck levels.
4. Click a channel percentage for exact volume, or use the fader. Double-click a fader to restore its configured default; right-click exposes **Set current as default**. A reset does not change other channels or enable routing.

### Monitor output rocker

Open **Routing & Outputs**, select exact physical headphones and speakers in their two selectors, then use **Use Headphones** or **Use Speakers**. After saved destinations are verified, the top-right rocker switches only your Personal playback destination, not Stream Mix. If routing is stopped, prefer the next output for subsequent setup; do not assume a disabled rocker can change a physical output. Verify the selected/confirmed indicator and levels before listening.

Optional in-app hotkeys for the rocker or Stream master are under Routing & Outputs. Choose your own unused shortcuts and save. Linux shortcuts operate while Freddy is active; Stream master rearming still requires confirmation.

### Broadcast mix

1. Keep the audience capture source off while planning.
2. Select STREAM ON for only the channels intended to enter the broadcast mix.
3. Verify and set distinct Stream gain controls; check the actual Stream Mix meter.
4. Arm the Stream master deliberately, review any confirmation and make a local test recording.
5. Hold the Stream master off if you need to stop all Freddy Stream branches. This does not switch your headphones or mute unrelated OBS capture sources.

Never assume that the application being silent means the broadcast is silent. Always verify the recorder/streamer's own meters and a test recording.

## 6. Microphone, feedback and effects

![Microphone effects rack](screenshots/linux-mic-effects.png)

### Microphone routing

Use one microphone chain only. If your hardware provides both direct and processed capture, choose deliberately which one will be included.

1. Confirm your physical mic in Linux Sound → Input, with a comfortable input level. Use headphones to avoid feedback.
2. In Application Mixer, select the specific physical microphone. Check **Include selected physical microphone in stream** only if you intend microphone capture. Confirm **SETUP FREDDY AUDIO** again.
3. Confirm the mic capture link. Leave Mic **PERSONAL OFF** unless you are deliberately setting up separate private monitoring; do not assume changing a voice-meter control creates a broadcast route.
4. Enable Mic STREAM and the Stream master only when you intend the microphone to be heard in the broadcast.
5. To stop physical mic capture, turn Stream off first, uncheck mic inclusion and confirm Setup again, or explicitly remove Freddy-owned devices. Turning just a meter off is not the same as stopping an active stream link.

### Independent meter and monitoring consent

The dashboard **Voice Monitor** is a separate function. Select the physical OS microphone and explicitly enable **Live mic meter**; the app discards the local meter samples rather than recording or transmitting them. Changing/unplugging the input resets consent. The **Listen to my mic** control is an optional local listening function; use headphones, keep the level low and turn it off to prevent echo. The microphone meter, voice commands, microphone capture and Stream inclusion require independent approval.

### Processing rack

Mic Effects opens the same per-channel processing rack used for other supported playback channels. Available controls include trim, pan, soft noise suppression, gate, high-pass/4-band EQ, compressor and limiter, plus preset selection, bypass, A/B and reset. Noise suppression is adjustable low-level attenuation, not an AI background-noise isolator. Presets are starting points, not measured recommendations for every voice.

1. Set up and verify native Freddy routing first; map the channel.
2. Select **Mic Effects** or the relevant channel's FX button. Select Personal FX or Stream FX.
3. Review the rack, select a preset or adjust controls. Inactive preview settings do not process audio.
4. Turn **OFF the matching native destination branch** (Personal or Stream) before starting the processed branch; Stream FX additionally needs the Stream master enabled. This prevents duplicate dry/processed audio.
5. Click **Start FX**, read the destination-specific confirmation. The processed path is local/session-only, starts bypassed and does not create physical mic capture. Anyone capturing an enabled Stream mix may hear it.
6. Once the branch is verified active, turn bypass off, then adjust one effect at a time. Use actual input/output peak meters when available. Avoid clipping and sudden gain changes.
7. Click **Stop FX** before re-enabling the native destination. The native branch remains off until you deliberately enable it.

If the rack shows inactive or N/A, don't claim its controls are affecting sound. Missing endpoints, other route operations or unavailable local PCM block processing.

## 7. OBS or another recording application

For the native Linux mix, let Freddy combine your intended Stream branches and use that combined mix in the streaming software.

1. With the broadcast stopped, add/select an OBS audio capture source that can read the **Freddy Stream Mix monitor** exposed by your Linux audio server.
2. Keep its normal monitoring path off unless explicitly needed and understood. Do not route OBS playback back to the Stream Mix.
3. Disable duplicate Desktop Audio, mic and individual app capture sources that would otherwise carry the same audio. Review every active recording/stream track; don't disable unrelated intentional inputs.
4. Test Game, Chat, Media, Aux and Mic one at a time with Personal and Stream toggles, then record a short local test.
5. Confirm OBS's source meter and playback of the recording. A Freddy gate cannot mute an unrelated OBS source.

For optional OBS integration mode, open **Routing & Outputs**, choose the OBS mode and use the built-in authenticated local OBS WebSocket setup; enable OBS's own server in OBS, enter the corresponding local connection settings and select the exact existing OBS inputs. Never share its password or expose its port to the Internet. OBS mode controls OBS monitoring and the configured streaming track, not native Linux device routing or every recording/VOD track. Use native mode when you want Freddy's direct Linux playback moves. Do not combine duplicate capture paths.

## 8. Soundboard, MIDI, RGB and visual effects

![Soundboard](screenshots/linux-soundboard.png)

- **Soundboard** provides 80 local pads with searchable names and Stop all sounds. Use **Sound Library** to choose and preview your own authorised sound files; assign the desired pad and test it locally before broadcast. If no sound plays, reselect the file path and verify the application's current output.
- To send soundboard playback or Freddy AI speech to the mix, play an authorised short test sound, locate the corresponding actual playback stream, and deliberately route it to Aux. Avoid routing the combined mix back to the soundboard.
- **MIDI / Programmer** and **Devices**: connect an OS-visible compatible MIDI device, refresh/rescan, choose and connect its input, then use MIDI Learn on the intended pad or fader. Test absolute CC/pitch-bend or note mappings before broadcast. Use Clear binding only for the selected action. Supported APC Mini MK2 RGB behavior does not imply every MIDI controller's proprietary lighting works.
- **RGB Studio**: choose on-screen effects and supported connected hardware effects. Hardware control depends on device detection; screen animation is not proof a hardware controller is responding.

![Visual effects](screenshots/linux-visual-effects.png)

**Mixer Effects** (visuals) is distinct from **Mic Effects** (audio processing). Adjust ring style, animation, size, sensitivity, glow decay, and colour. Wave/radial modes show measured peak history, not frequency bands. The explicitly selected output-monitor FFT option measures actual bass/mid/treble from a verified existing playback monitor, session-only. N/A/no meter means unavailable, not verified silence. Turning visual settings on/off does not change routing.

Optional **Voice Commands** uses local speech recognition when you explicitly install a compatible model and enable listening; recognition depends on the microphone and environment. Optional **Freddy AI Link** connects an independently running authorised Freddy AI server with compatible TLS and permissions. Studio itself is not a standalone language model. Never share pairing codes or credentials.

## 9. Optional phone remote

![Remote Control (disabled)](screenshots/linux-remote-control.png)

The desktop Remote Control feature is local-only by default. It supports confirmed mixer volume and mute, not remote audio capture, DSP/routing setup, file access or MIDI programming. The separate Android remote app is a testing release, not Freddy AI Home/Connect.

1. First finish desktop configuration and test local faders.
2. Connect the desktop and phone to the same **trusted private** home/LAN network. Open **Settings → Remote Control → Android app**. Choose a detected LAN address or the actual private IPv4 from your normal Linux network settings. Do not use a public IP, guest network, router address or loopback address.
3. Explicitly enable the secure remote on the exact displayed private address. Optional local discovery can fill the phone's WSS address; it does **not** establish trust or connect automatically.
4. On the official [Freddy Stream Studio Remote Android testing release](https://github.com/softwarefreddy/Freddy-Stream-Studio-Remote/releases), open the app, enter the exact displayed WSS address and compare the complete displayed certificate SHA-256 fingerprint. Only proceed if every character matches on your own desktop. Enter the new expiring one-time code yourself. Never disclose codes, private keys or tokens.
5. Verify the desktop client count and a small volume/mute change in both directions. No audio is transmitted to the phone.
6. Disable the remote from the desktop when finished. It stays off at the next launch. If a code expires, the address changes or pairing fails, stop and re-enable to generate the new credentials.

The optional reusable local certificate retains an identity only on the same private IP under supported conditions; each session still uses a new one-time code. Use Forget saved local certificate / disconnect to revoke it. Never share certificate private keys.

The **Browser / iPhone / iPad** pilot requires a device-trusted TLS certificate chain, matching PEM private key and exact selected private IPv4 in the certificate SAN. Use a certificate from your established trusted administrator, and normal OS/browser trust. If a device cannot validate TLS, leave browser mode disabled. Do not bypass name, expiry or trust warnings. No plain HTTP fallback. Physical iPhone/iPad testing remains outstanding. Use the complete in-app Connection guide for supported pairing steps and certificate requirements.

Keep network protections enabled. Do not forward the ports or expose a listener publicly. Any bring-your-own Cloudflare setup mentioned in the in-app guide is planning only and is not an operational integration in this release.

## 10. Profiles, backups and updates

![Profiles](screenshots/linux-profiles.png)

**Settings → Profiles & Backups** lets you export your own configuration and import it later (restart required). Keep a copy in a private folder; review what your configuration contains before sharing it, and never publish secrets or private paths.

Optional **Remember Personal ON channels on opening Studio** in Application Mixer restores an explicitly approved, previously verified native physical playback selection on a clean audio session. It is off until you opt in. It does not start Studio automatically at OS login, re-arm Stream or automatically capture the microphone. Unavailable/ambiguous saved devices cause a safe stop rather than a fallback. If you want to start completely manually, uncheck remembered startup.

![Updates and package backup manager](screenshots/linux-updates.png)

- Use **Support → Updates → Check GitHub for updates**. Preview releases are excluded by default.
- New Linux versions use the official complete `.deb` for Studio. Close Freddy, verify SHA-256, install the newer corresponding package over the current installation using APT/your graphical installer, then reopen. No manual uninstall is necessary. Do not use a Windows ZIP/EXE.
- The older Linux signed-ZIP verifier remains installed and rejects unsigned, invalid, untrusted, equal/older and wrong-platform archives. New signed ZIP updates are paused until publisher signing custody is restored. No bypass is available or recommended. Use the current official full DEB instead.
- Under **Backup & Restore — application version**, keep the exact original installer. Rollback only accepts an exact trusted supported release checksum; it is not a generic extraction of installed files. Use Ctrl/Shift to select multiple local backups for deletion, confirm the selection, and restore only one validated archive at a time. This is separate from personal profile export.
- **Resources** provides local current-process CPU/RAM, system CPU/RAM, disk and supported NVIDIA GPU/VRAM measurements. A missing reading is shown unavailable. Smooth gauges/pause affect the visual dashboard; nothing is uploaded as telemetry.

![Resources](screenshots/linux-resource-monitor.png)

## 11. Troubleshooting and support

Do troubleshooting off-air. If unsure what the audience can hear, stop the recorder/broadcast until verified.

| Symptom | Check |
| --- | --- |
| Audio server unavailable / no devices | Verify the local desktop audio service in Linux Sound, reconnect the physical device, choose a physical default and Refresh. Remote audio servers are unsupported. |
| Six Freddy devices not ready | Application Mixer → select actual physical output → Setup Freddy Audio; read readiness. If a partial route cannot be verified, stop rather than repeatedly pressing Setup. |
| Fader shows Pad row, N/A or Preview only | Quick Map after verified setup. Select the intended **Output** endpoint. N/A is unavailable; it is not measured silence. |
| App chip missing | Start its audio; a muted, paused, zero-volume or unknown session may be absent from the main tray. Look in Application Mixer or View all for detected sessions; refresh after a restart. |
| Drop refused | Verify local native mode, six devices, exact target, activity and no other pending operation/FX branch. If target is on air, use the required explicit live permission and confirmation, or choose an off-air destination. |
| Music moves but cannot be heard | Confirm Personal gate ON for the correct channel, physical output selection, unmuted source/output and moderate gain. Check ordinary Linux playback independently. |
| Stream has no sound | Confirm desired Stream gates, master and correct Stream Mix monitor selected in the recording app. Check actual capture meters and recording. |
| Echo or feedback | Stop mic listening, use headphones, avoid both dry/processed parallel capture, avoid duplicate OBS capture and never feed Stream Mix back into itself. |
| FX knobs have no sound effect | Inactive/bypassed preview cannot affect audio. Verify mapped native source, correct destination, matching native branch OFF, processed branch started and verified, then bypass OFF. |
| Phone cannot connect | Verify desktop controls locally first, same trusted LAN, matching address, full TLS authentication and fresh one-time code. Disable and regenerate if stale. Never bypass TLS or firewall controls. |

**Restart Audio Interface:** in Audio Mixer or Application Mixer, click Restart Audio Interface only while off-air and after other operations stop. It restarts only Freddy-owned route links, not the OS sound service or virtual devices. It may reopen previously confirmed Personal non-mic links only at their verified safe gain; unverified or non-unity links may remain off. Stream and physical mic remain OFF. If the interface was already stopped, run explicit Setup instead. If cleanup cannot be verified, do not broadcast.

Read-only local diagnostics you may run from your normal graphical Linux account:

```bash
pactl info
pactl get-default-sink
pactl get-default-source
pactl list short sinks
pactl list short sources
pactl list short sink-inputs
pactl list short modules
```

These commands display your own local audio information; they do not change it. Review the output and redact machine paths, application details and private data before attaching to a support report. Normal launch failures can be diagnosed with the app's packaged diagnostic command (see **Help & Documentation**); do not run the GUI as root.

### Removing or repairing

Stop recording/streaming and use **Application Mixer → Disable / remove Freddy devices** first, to remove only verified Freddy-owned routing nodes. Existing applications assigned to those outputs may fall back to an OS output; check Linux Sound afterward. Uninstall the package through your OS package manager if needed. A normal upgrade preserves your per-user settings. Export profiles and retain important authorised audio files before altering the installation. Do not blindly delete your home configuration, system audio folders or unrelated modules.

![Help and documentation](screenshots/linux-help.png)

### Official links

- [Freddy Software website](https://freddysoftware.com/)
- [GitHub downloads and release notes](https://github.com/softwarefreddy/softwarefreddy/releases)
- [Freddy Stream Studio public source](https://github.com/softwarefreddy/Freddy-Stream-Studio-Source)
- [Freddy Software YouTube](https://www.youtube.com/@FreddySoftware)
- [Optional support through Ko-fi](https://ko-fi.com/freddyai)

Freddy is free to use; donations are optional. No third-party Windows driver or paid voice account is needed for native Linux audio mixing. For support, describe your Linux distribution/version, audio backend, desired device, channel, exact error, and whether you're testing Personal or Stream. Include a redacted screenshot and **Copy status** only after reviewing it.

![Support Freddy](screenshots/linux-support-freddy.png)
