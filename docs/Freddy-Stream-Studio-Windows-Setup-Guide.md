# Freddy Stream Studio — Windows audio setup

Freddy Stream Studio combines your existing Windows audio devices with a local mixer. The recommended full setup provides independent headphone/speaker listening and stream mixes, multiple application channels, and optional microphone processing. Freddy does **not** install or redistribute third-party virtual audio drivers, rename Windows devices, or automatically change Windows defaults.

This guide covers the Version 1 Windows mixer and the latest approved Profiles maintenance update.

## 1. Download and install

1. Use the official [Freddy Software GitHub](https://github.com/softwarefreddy) and the Windows Studio or Complete installer listed on the latest release. Complete includes Freddy AI; Studio-only does not.
2. Back up your existing audio route choices, profiles and MIDI bindings before a major change. Use **Support → Updates** for Freddy update ZIPs. Do not extract a ZIP over a running installation.
3. Finish the installer, then launch one copy of Freddy Stream Studio. If Freddy is already running in the Windows notification area, use its tray icon or click its shortcut again to restore the existing window. Use **Quit** from the tray when you actually want to exit.
4. Windows installers are currently unsigned. Download only official Freddy releases and compare the published SHA-256 checksum. Do not disable Windows security or bypass security warnings as a routine setup step.

## 2. Choose your audio setup

| Setup | What you need | What you get |
| --- | --- | --- |
| Full VB-Audio (recommended) | VB-CABLE A/B/C/D, free VB-CABLE, Hi-Fi Cable, headphones and optionally speakers | Four app channels, a separate Monitoring source, independent personal and broadcast buses |
| Four VB-Audio channels | A/B/C/D, separate Hi-Fi Cable, headphones/speakers | Game, Media, Chat and Aux with separate personal and broadcast buses |
| Single free VB-CABLE | One free cable, plus separate Hi-Fi Cable for broadcast | One shared source; separate mixes only if both cables are available |
| SteelSeries Sonar | SteelSeries GG and its working Sonar virtual endpoints | Existing Sonar audio controls. Personal/stream routing inside Sonar stays under GG control |
| Basic physical output | A normal Windows audio output | Direct endpoint/per-app volume control where supported; no independent broadcast bus is created |

Linux uses a different native audio stack; do not install these Windows VB-Audio drivers on Linux.

### Official driver sources — installed separately

- [VB-Audio virtual cables](https://vb-audio.com/Cable/VirtualCables.htm): free VB-CABLE and Hi-Fi Cable information.
- [A+B official shop](https://shop.vb-audio.com/en/win-apps/12-vb-cable-ab.html) and [C+D official shop](https://shop.vb-audio.com/en/win-apps/24-vb-cable-cd.html).
- [VB-Audio licensing](https://vb-audio.com/Services/licensing.htm). Drivers and licensing remain with VB-Audio, not Freddy.
- [SteelSeries Sonar](https://steelseries.com/gg/sonar), optional. If you choose Sonar, launch GG first and wait until Sonar is ready before launching Freddy.

Install only the devices your chosen setup needs using the vendor’s instructions. Restart Windows only if the vendor’s installer requires it. In Windows Sound settings, check that each needed playback/recording endpoint is enabled. Prefer matching 48 kHz stereo formats where both endpoints support them; do not select the 16-channel cable variants. A virtual cable’s **Input** is its playback endpoint and **Output** is its recording endpoint.

## 3. Recommended full routing (verified mapping example)

This mapping was tested on a Windows machine with ordinary stereo VB-Audio cables. It deliberately uses **B for Media and C for Chat**. Other assignments are valid if each app playback Input is paired to the corresponding capture Output. The older Auto-map VB-Audio fill-blanks tool suggests B for Chat and C for Media; review the labels and choose the intended pair rather than using both mappings at once.

| Freddy channel | App playback destination in Windows | Freddy recording source in Routing |
| --- | --- | --- |
| Game | CABLE-A Input (VB-Audio Virtual Cable A) | CABLE-A Output (VB-Audio Virtual Cable A) |
| Media | CABLE-B Input (VB-Audio Virtual Cable B) | CABLE-B Output (VB-Audio Virtual Cable B) |
| Chat | CABLE-C Input (VB-Audio Virtual Cable C) | CABLE-C Output (VB-Audio Virtual Cable C) |
| Aux | CABLE-D Input (VB-Audio Virtual Cable D) | CABLE-D Output (VB-Audio Virtual Cable D) |
| Monitoring (optional extra named channel) | CABLE Input (VB-Audio Virtual Cable) | CABLE Output (VB-Audio Virtual Cable) |
| Mic | Not an app playback destination | Explicitly selected physical microphone OR virtual microphone |
| Stream Mix | Output master, never a recording source | No source; set Stream output to Hi-Fi Cable Input |

**Signal path:**

```text
Game / Media / Chat / Aux apps
    → CABLE-A/B/C/D Input (playback)
    → matching CABLE-A/B/C/D Output (recording)
    → Freddy channel fader / effects / independent bus gates
          ├─ PERSONAL → selected headphones OR speakers
          └─ STREAM   → Hi-Fi Cable Input
                        → Hi-Fi Cable Output (recording)
                        → OBS / TikTok LIVE Studio
```

Do not assign Hi-Fi Cable Output back into a Freddy source when Hi-Fi Cable Input is your Stream output. Never pair a source with the very same cable as a destination, including standard and A–D cables. The free standard VB-CABLE and Hi-Fi Cable are distinct devices; the verified maintenance fix prevents confusing them while retaining feedback protection.

## 4. Configure Freddy’s Universal Stream Mix

1. Open **Audio Mixer → Routing**, or **Routing & Outputs** in the sidebar.
2. If a previous route is running, press **Stop / disconnect** and wait until inactive. Select **Universal Stream Mix**, then **Scan recording and playback devices**.
3. For each channel choose the matching recording-side Output in the table above. Leave unwanted channels unassigned. A Monitoring channel is optional; if you only have the default six faders, configure the four A–D sources and leave it out.
4. Explicitly select your own physical headphones as **Personal headphones**. Optionally select a different physical device as **Personal speakers**. Do not choose virtual cables for private monitoring. Select **Hi-Fi Cable Input** as **Stream output**.
5. Leave Mic unassigned unless you intentionally need it and have chosen the exact source. Confirm the preview before clicking **Start universal mix**. Start opens selected recording devices locally; it does not save recordings. Turn on only the Personal gates you want to hear and leave Stream source/master gates OFF until you are ready to broadcast.
6. Play a test sound from one app at a low volume. Confirm the correct Freddy channel meter responds. Turn on its Personal gate and the Personal master as needed; confirm you hear it on your chosen physical output. Repeat for each app. Verify other channels and Stream remain silent.
7. The **Headphones / Speakers** rocker switches only Freddy-routed Personal audio. It does not select the Windows default device or alter broadcast routing. If both are playing, check for a second Freddy instance or a separate playback/monitor path.

## 5. Assign apps to faders

Start playing audio in the app so Windows creates an actual audio session. In Windows **Settings → System → Sound → Volume mixer**, expand the app and choose its **Output device** (the playback-side `Input` from the routing table). Keep its Input device unchanged unless you intentionally configure a microphone. Some apps must stop and resume playback or be restarted to adopt the selected output.

In Freddy, drag the active app chip from **Unassigned apps** at the bottom or Application Mixer to the intended channel. A chip shows detected active playback, not every running program. Silent/inactive apps may disappear from the live mixer, while their saved membership remains. An ordinary app-group assignment controls that application’s volume where supported; it does not by itself change the Windows playback endpoint.

The Version 1 Windows maintenance build includes optional automatic per-app output moves for the exact tested Windows 11 build, when the compatible mode is explicitly enabled. A move is confirmed only after Freddy detects the actual output on the expected cable. Unsupported Windows builds, ambiguous sessions or endpoints, pending/unverified moves, or unavailable targets may require the manual Windows Volume Mixer workflow. This is not a universal Windows routing guarantee. An app that would newly become audible on stream still requires explicit authorization; do not turn on live moves unintentionally. Freddy never automatically changes Windows system defaults or the microphone when moving an app.

## 6. Personal and Stream levels

- **Personal** is your private listening bus. Enable it only for sources you want to hear.
- **Stream** is the independent audience bus. Enable only the sources you mean to broadcast. The Stream Mix master controls the bus without overwriting individual channel selections.
- **P/S gain** controls the corresponding bus’s level. The main fader controls the configured source. Mute/gate states, route availability and the master may prevent a signal reaching the output.
- Double-click a fader to return to its configured default where available. Use the channel menu to set a safe current default. It will not automatically set every hardware device to 100%.
- The **Mic Effects** rack offers noise attenuation, gate, EQ, compressor, limiter, bypass and presets for supported Freddy-owned processed routes. Disabled effects are not active processing. Soft noise attenuation is not the same as AI noise cancellation.

## 7. Microphones and optional processors

Choose one chain and keep it consistent:

```text
Physical microphone → Freddy Mic input
OR
Physical microphone → NVIDIA Broadcast or Voicemod → that processor’s virtual microphone → Freddy Mic input
```

If using Voicemod, turn **Hear Myself** OFF unless you deliberately want private monitoring. Avoid chaining multiple virtual microphones or enabling Windows “Listen to this device” alongside Freddy. Do not add both physical and processed microphones to the same broadcast; this causes duplicate voice, echo or feedback. Start with Mic Personal and Mic Stream OFF; test a low level with headphones and enable only the intended bus. No automatic microphone capture should be enabled until the exact recording source has been reviewed and explicitly permitted.

## 8. OBS / TikTok LIVE Studio

1. In your streaming app, add an audio input/capture source using **Hi-Fi Cable Output (VB-Audio Hi-Fi Cable)**. This is the recording side of the separate Freddy Stream bus.
2. Disable duplicate Desktop Audio or direct microphone captures when those same sounds are already in Freddy’s Hi-Fi Stream feed. If you need separate tracks, configure them intentionally and verify them with an offline test recording.
3. Keep capture/monitoring from returning to an input used by Freddy; this can create loops. Do not route streaming-app monitoring back to Hi-Fi Cable Input.
4. Play each desired source, enable its Freddy Stream gate and Stream Mix Stream master, and verify the corresponding meter in both Freddy and the streaming app. Other sources should remain absent. Test off-air first; a local meter is not a guarantee that the audience receives exactly the intended mix.
5. Alternatively, the **OBS integration** mode uses your own local OBS WebSocket server and verified mapped OBS inputs; it is separate from Universal Mix and has distinct gain/monitoring limitations. Do not run multiple routing engines at once.

## 9. Save the configuration and restart safely

After successful off-air testing, Routing offers **Start saved Universal Mix when Freddy opens** (optional). It rechecks exact saved available devices; it never guesses another endpoint. The separate **Remember manually enabled Personal channels** preference restores only eligible unchanged previously approved listening sources. Stream starts OFF, and non-VB recording inputs including microphones require separate exact permission. Do not confuse this with Windows login autostart.

**Restart Audio Interface** stops/reopens only Freddy’s owned route devices, not Windows or drivers. It returns Stream and mic Personal disarmed; previously enabled safe exact ordinary cable Personal routes may restore where verified. Use **Stop / disconnect** and wait for inactive before changing physical mappings or applying a profile. If native device cleanup is not confirmed, do not re-arm the route; retry Stop after the audio application releases the device.

## 10. Profiles — recommended setups

The latest maintenance update places **Recommended Setups** inside **Settings → Profiles**, alongside the existing **My Profiles** visual preset section. Existing Export, Import and Restore visual preset actions remain separate and do not alter audio routing.

Stop/disconnect Universal Stream Mix and clear Solo. Select **Scan devices and choose Studio Profile**. Freddy recommends the most capable exact compatible cable setup detected. Preview the specific playback/capture pairs, select a physical Personal output, optionally a distinct speaker and an exact microphone. Only the full/four-channel/single-cable choices with the required unique stereo pairs can be applied. Sonar and Basic are guide-only; unavailable/ambiguous setups are not guessed.

Cancel is non-mutating. Apply backs up only the previous local routing fields, saves the selected mapping and disables automatic capture/startup for the changed configuration. Existing gains, app membership, MIDI, FX and unrelated settings are retained. Review the mapping and start the mix separately; applying a profile does not start capture or broadcast. Re-enable exact optional startup preferences manually after off-air validation if desired.

## 11. Troubleshooting

| Symptom | Check |
| --- | --- |
| App does not appear | Start playing audio; check Windows Volume Mixer. Silent/inactive apps are hidden from live chips but their saved membership is retained. |
| App chip moves but source meter stays silent | Confirm actual Windows Output device matches the configured cable Input, and that Freddy captures the matching Output. Restart the app playback if Windows has not adopted the new endpoint. |
| Headphones/speakers selection seems wrong | Check the exact physical outputs, Personal master/source gates, duplicate Freddy instances and direct Windows monitoring. |
| No audience audio | Check Stream source gate, Stream Mix master, source gain/mute, Hi-Fi Cable Input in Freddy and Hi-Fi Cable Output in OBS/TikTok. |
| Echo, buzz, doubled voice | Mute/disconnect duplicate captures or monitoring. Do not use the same virtual cable as a source and destination. Start with microphone monitoring off. Lower levels and test one route at a time. |
| Sonar hangs or devices missing | Start GG first, verify Sonar ready, then launch Freddy. If using Universal Mix instead, choose VB-Audio endpoints rather than overlapping Sonar routes. |
| A device is unavailable | Stop routing, check Sound settings, rescan, choose exact existing endpoint. Do not use a similar 16-channel device or guess another output. |
| Update cannot install | Stop/disconnect routing, wait for inactive, use Support → Updates and the official matching Windows ZIP. Quit the tray copy if necessary. Keep your backup. |

Additional supported guides: [Microsoft Windows default audio endpoint selection](https://learn.microsoft.com/windows-hardware/drivers/audio/default-audio-endpoint-selection), [Freddy Audio Setup helper](https://github.com/softwarefreddy), and [Freddy Software](https://freddysoftware.com/).

*Test coverage: successful physical Windows audio and automatic output moves have been observed on the configured development PC; hardware, app versions and Windows builds differ. Linux and other platforms require their own setup instructions. No driver, third-party software or Windows security change is included by Freddy.*


## Illustrated walkthrough

Seven new 1920 × 1080 captures from the actual Version 1 Windows application running in an isolated example profile. These are native interface captures, not mockups. No live audio playback, microphone capture, device writes, routing, MIDI or streaming was performed.

[Explore the complete Windows and Linux screenshot gallery](SCREENSHOT-GALLERY.md).

### Six-channel mixer

The six faders and separate Personal and Stream controls; routes are inactive and unavailable meters remain N/A.

[![Actual Windows Studio — Six-channel mixer](windows/screenshots/01-mixer-controls.png)](windows/screenshots/01-mixer-controls.png)

[View full-size screenshot](windows/screenshots/01-mixer-controls.png)

### Routing preview

Example output endpoints are shown for review; routing was not started.

[![Actual Windows Studio — Routing preview](windows/screenshots/02-routing-preview.png)](windows/screenshots/02-routing-preview.png)

[View full-size screenshot](windows/screenshots/02-routing-preview.png)

### Recommended Setups preview

Review the suggested mapping before applying it; no setup was applied during this capture.

[![Actual Windows Studio — Recommended Setups preview](windows/screenshots/03-setup-preview.png)](windows/screenshots/03-setup-preview.png)

[View full-size screenshot](windows/screenshots/03-setup-preview.png)

### Microphone effects

Effects rack and controls with bypass still active; no microphone was captured.

[![Actual Windows Studio — Microphone effects](windows/screenshots/05-mic-effects.png)](windows/screenshots/05-mic-effects.png)

[View full-size screenshot](windows/screenshots/05-mic-effects.png)

### Resource Monitor

Actual read-only readings from the isolated Windows test machine, not a performance benchmark.

[![Actual Windows Studio — Resource Monitor](windows/screenshots/06-resources.png)](windows/screenshots/06-resources.png)

[View full-size screenshot](windows/screenshots/06-resources.png)

### Updates and maintenance

Package and backup controls are visible; no update check or installation was performed.

[![Actual Windows Studio — Updates and maintenance](windows/screenshots/07-updates.png)](windows/screenshots/07-updates.png)

[View full-size screenshot](windows/screenshots/07-updates.png)

### Soundboard

The actual soundboard pad layout; no sound was played.

[![Actual Windows Studio — Soundboard](windows/screenshots/08-soundboard.png)](windows/screenshots/08-soundboard.png)

[View full-size screenshot](windows/screenshots/08-soundboard.png)
