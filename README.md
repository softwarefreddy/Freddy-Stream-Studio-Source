# Freddy Stream Studio

**A practical audio workspace for streamers, creators and gamers.**

Freddy Stream Studio puts your mixer, app levels, soundboard, MIDI mapping and audio-reactive visuals into one desktop application. It is independently developed in British Columbia, Canada, and the core mixer can be used without a Freddy AI server.

[Website](https://freddysoftware.com/) · [Download Version 1](https://github.com/softwarefreddy/softwarefreddy#downloads) · [Full screenshot gallery](docs/SCREENSHOT-GALLERY.md) · [Watch the Resource Monitor demo](https://youtu.be/_PB37xPR0_8) · [Support Freddy](https://ko-fi.com/freddyai)

![Illustrated six-channel mixer, app controls, MIDI, soundboard and resources](freddy-stream-studio-overview.svg)

## Version 1 downloads

**Recommended Setups (Windows):** the latest approved release adds exact detected audio setup choices under Settings → Profiles, alongside My Profiles. Preview before applying; applying saves a routing backup and never starts capture or broadcast. Linux remains on its previous official package.

## Configuration & Setup Guides

**[Explore the full program-in-action screenshot gallery — 14 actual screenshots](docs/SCREENSHOT-GALLERY.md)**. Jump by feature or open the original image at full size.

- **Windows:** [Complete Windows configuration and setup guide](docs/Freddy-Stream-Studio-Windows-Setup-Guide.md). Learn VB-Audio mapping, independent Personal/Stream routes, microphone effects, OBS/TikTok, app routing and the new Settings → Profiles → Recommended Setups workflow. Includes safe setup and troubleshooting instructions; Windows installers remain unsigned.
- **Linux:** [Complete illustrated Linux configuration and setup guide](docs/linux/LINUX-SETUP.md), including native PulseAudio/PipeWire, profiles, routing, soundboard, resources, and 13 actual screenshots. These captures show the official Linux build in an isolated Qt desktop without attached physical hardware; they do not claim live audio hardware certification. Linux package contents are unchanged in this Windows maintenance release.

### Actual application screenshots

**1. Linux mixer — six faders and live control layout**

![Freddy Linux mixer, actual six-channel interface](docs/linux/screenshots/linux-mixer-controls.png)

**2. Linux routing — configure Personal and Stream outputs**

![Freddy Linux routing and outputs configuration](docs/linux/screenshots/linux-routing-and-outputs.png)

**3. Linux resource monitor — measured CPU, memory and graphics resources**

![Freddy Linux resource monitor, actual isolated test machine](docs/linux/screenshots/linux-resource-monitor.png)

**4. Windows application mixer — assigned apps and session counts**

![Freddy Windows application mixer, actual earlier developer screenshot excerpts](Freddy-Windows-Actual-Application-Mixer-Excerpts.png)

*Linux screenshots show the official build running in a controlled desktop without attached physical audio hardware. The Windows capture is from an earlier developer-tested build and cropped for privacy; it is not a fresh screenshot of the new Profiles update.*

**Audio Interface Update:** verified Windows private drag-and-drop moves no longer show unnecessary popups; silent/offline sources hide without deleting saved group assignments. New live stream exposure retains separate consent. Linux main tiles hide inactive, corked, muted, zero-volume and unverified sessions (state-based visibility); the Application Mixer retains all detected sources. Linux hardware remains untested. [Manual audio setup profiles](https://github.com/softwarefreddy/softwarefreddy/releases/latest/download/Freddy-Stream-Studio-Setup-Profiles.zip) include Game A / Media B / Chat C / Aux D, free monitoring, Hi-Fi and optional NVIDIA references. Not an importable preset.

**Regression checks:** verify private routing and live meters; ensure inactive cards hide while assignments persist; verify exposure consent, same-cable feedback blocking, owned-only restart with stream/mic gates off, tray restore and explicit Quit. Keep settings backed up and compare SHA-256 before installing.

- **Optional Windows setup helper:** [Freddy Audio Setup installer](https://github.com/softwarefreddy/Freddy-Stream-Studio-Source/releases/download/audio-setup-preview.1/Freddy-Audio-Setup.exe) · [Portable BAT](https://github.com/softwarefreddy/Freddy-Stream-Studio-Source/releases/download/audio-setup-preview.1/Freddy-Audio-Setup.bat) · [Full source and build instructions](https://github.com/softwarefreddy/Freddy-Stream-Studio-Source/releases/download/audio-setup-preview.1/Freddy-Audio-Setup-Source.zip). Lists endpoints and opens Windows settings; no automatic audio changes or drivers. Testing preview.
- [Windows audio configuration: VB-Audio, Voicemod, NVIDIA Broadcast, OBS and TikTok](Windows-Audio-Setup.md)
- [Ion Blue visual preset](Freddy-Ion-Blue-Visual-Preset.json) (visual settings only)
- [Windows Application Mixer screenshot excerpts](Freddy-Windows-Actual-Application-Mixer-Excerpts.png) (captured on the developer’s Windows computer, showing assigned applications and session counts; cropped for privacy)
- [Linux mixer screenshot](Freddy-Stream-Studio-Linux-Compact-Mixer.png) (actual application running in a UI test environment; native audio devices unavailable in this capture)


The main Freddy Software hub hosts Version 1 installers, release notes and checksums. Studio Version 1 includes the responsive six-fader mixer, visible Sources zones, detected/muted app chips, Unassigned Apps tray, View all inspector and automatic app routing. Windows native automatic routing is verified only on build 26300.10251. Exact Linux hardware and installer-wizard testing remain outstanding. This repository also hosts the reviewed Windows source candidate; the tagged source snapshot is not a reproducible-build equivalence claim for the packaged release.

| Platform | Version 1 download |
| --- | --- |
| Windows x64 | [Freddy Stream Studio installer](https://github.com/softwarefreddy/softwarefreddy/releases/latest/download/Freddy-Stream-Studio-Setup.exe) |
| Linux amd64 | [Freddy Stream Studio DEB](https://github.com/softwarefreddy/softwarefreddy/releases/latest/download/Freddy-Stream-Studio.deb) |
| Windows Complete | [Freddy AI + Studio installer](https://github.com/softwarefreddy/softwarefreddy/releases/latest/download/Freddy-AI-Stream-Studio-Complete-Installer.exe) |
| Linux Complete | [Freddy AI + Studio DEB](https://github.com/softwarefreddy/softwarefreddy/releases/latest/download/Freddy-Complete-Installer-Linux.deb) |
| Windows update | [Studio update ZIP](https://github.com/softwarefreddy/softwarefreddy/releases/latest/download/Freddy-Stream-Studio-Windows-Update.zip) (compatible Update Centre) |

[Studio Version 1 release notes](https://github.com/softwarefreddy/Freddy-Stream-Studio-Source/releases/latest) · [Previous Version 1 for rollback](https://github.com/softwarefreddy/Freddy-Stream-Studio-Source/releases/tag/v1.0.0) · [SHA-256 checksums](https://github.com/softwarefreddy/softwarefreddy/releases/latest/download/SHA256SUMS.txt). Windows installers are unsigned. Follow the [installation guide](https://github.com/softwarefreddy/softwarefreddy#getting-started); keep Windows security protections enabled. Linux uses PipeWire/PulseAudio and does not require Sonar.

### Controller integration (active testing)

[Freddy Stream Studio for Stream Deck](https://github.com/softwarefreddy/Freddy-Stream-Studio-Stream-Deck) is a separate, free local-first integration project for Stream Deck buttons and dials. A CLI-packaged plugin preview, source and 14 device layout recipes are available. Native hardware testing and the separate Studio bridge release are pending; compatibility is not certified.

## What this Windows source candidate includes

- Six default mixer faders: Game, Chat, Media, Aux, Stream Mix and Mic.
- Individual Windows playback-session volume and mute, with independent application trims and master gain.
- Standard MIDI controller mapping, 80 soundboard pad positions, lighting and reactive display effects. Exact supported physical hardware requires testing.
- Optional SteelSeries Sonar support using existing Windows audio endpoints; Sonar is not required for normal mixer use. Launch GG and allow Sonar to initialise before opening Freddy when using it.
- 99 included public-domain/CC0 sound effects (72 default mappings), with original source and creator credits. No commercial music is bundled. Legacy WAV packs are omitted.
- Optional local voice tools and optional paired Freddy AI companion. Local mixer operation needs no Freddy server.
- A simple local source-snapshot creation and inspection feature. Code update ZIP execution and automatic restoration are intentionally disabled until an authenticated update path is reviewed. Use the official installer for version changes.

## Windows setup: VB-Audio virtual cables (experimental AURA routing)

Freddy Stream Studio can use the Windows audio endpoints that an independently installed virtual cable provides. The following is a **recommended testing layout**, not a hardware-certified configuration. Separate Personal/Stream capture and playback requires a matching AURA Control Hub test build with a verified, enabled Freddy-owned Universal Mix route. Version 1 and the reviewed source candidate above may not expose this full routing workflow. If a device or route is unavailable or fails verification, do not force it; use the existing Windows per-app mixer and OBS app capture instead.

### Optional VB-Audio add-ons — official downloads and licensing

These are third-party products, not Freddy drivers. Install them yourself from the vendor and keep the original signatures. They are optional and are not bundled, modified, rebranded or redistributed by Freddy Software. Choose licences/donations appropriate to your use; the additional paired cables require their own vendor download entitlement.

| Add-on | Suggested role | Official link |
| --- | --- | --- |
| VB-CABLE (standard, optional) | A spare virtual audio path for other applications | [VB-CABLE](https://shop.vb-audio.com/en/win-apps/11-vb-cable.html) |
| VB-CABLE A + B | Game and voice chat | [Get A+B](https://shop.vb-audio.com/en/win-apps/12-vb-cable-ab.html) |
| VB-CABLE C + D | Media and auxiliary apps | [Get C+D](https://shop.vb-audio.com/en/win-apps/24-vb-cable-cd.html) |
| Hi-Fi Cable + ASIO Bridge | Dedicated stereo broadcast output; ASIO bridge optional | [Get Hi-Fi Cable & ASIO Bridge](https://shop.vb-audio.com/en/win-apps/19-hifi-cable-asio-bridge.html) |

[Official downloads and manuals](https://vb-audio.com/Cable/) · [VB-Audio licensing](https://vb-audio.com/Services/licensing.htm)

### 1. Recommended signal flow

Each virtual cable has a playback device named **Input** and a recording device named **Output**. Your application plays into Input; the mixer receives that cable's Output. Do not reverse them. Hi-Fi Cable is reserved for the mix going to the streaming software, not individual apps.

```mermaid
flowchart LR
    G[Game] --> A[CABLE-A Input to Output]
    D[Discord or voice chat] --> B[CABLE-B Input to Output]
    M[Browser or media] --> C[CABLE-C Input to Output]
    X[Freddy AI or aux app] --> V[CABLE-D Input to Output]
    A --> F[Freddy Universal Mix]
    B --> F
    C --> F
    V --> F
    MIC[Physical microphone] --> F
    F --> P[Personal mix]
    F --> S[Stream mix]
    P --> HP[Headphones or speakers]
    S --> H[Hi-Fi Cable Input to Output]
    H --> O[OBS or TikTok LIVE Studio]
```

*Diagram: intended AURA test routing. It is not a screenshot or evidence of a verified hardware run.*

| Channel | Application playback / Windows output | Freddy recording source |
| --- | --- | --- |
| Game | CABLE-A Input | CABLE-A Output |
| Chat | CABLE-B Input | CABLE-B Output |
| Media | CABLE-C Input | CABLE-C Output |
| Aux | CABLE-D Input | CABLE-D Output |
| Mic | Not a playback cable | Your real USB, XLR interface or internal microphone |
| Stream Mix | Freddy stream playback: Hi-Fi Cable Input | External streaming app captures Hi-Fi Cable Output |

### 2. Install and configure Windows 11

1. Close OBS, Freddy and other audio applications. Download the original VB-Audio packages above, extract them, run the correct vendor installer for your Windows architecture as administrator only for installation, and reboot as instructed by the vendor. Never disable driver-signature enforcement or Windows security protections.
2. Open **Start > Settings > System > Sound**. Under Output, keep your physical headphones (or speakers) selected as the normal default. Under Input, choose your physical microphone. Retain the original settings if you intend to switch back.
3. Open the games, Discord, browsers and other sources, and start playback so Windows discovers their active audio sessions. Open **Settings > System > Sound > Volume mixer > Apps**. Expand each app's entry and choose its playback device from the table. Alternatively, use the application's own audio output selector; restart it if it retains its old endpoint. Leave Discord's microphone input on the real mic unless you deliberately configure a separate processed mic path.
4. Open **Settings > System > Sound > More sound settings**. In **Playback**, select each cable's Input > Properties > Advanced. In **Recording**, select the matching Output > Properties > Advanced. Aim for stereo 48,000 Hz throughout where available. For Hi-Fi Cable specifically the sample rates must match at both ends. If 48 kHz is unsupported, choose the same available format at both ends, and match the mixer/streaming application's rate. Do not enable Windows **Listen to this device** on cables used by Freddy, which could duplicate monitoring or form a feedback loop.
5. For Windows 10, the comparable controls are **Settings > System > Sound > App volume and device preferences** and the classic Sound control panel. Windows 10 support varies with the installed applications and drivers.

### 3. Configure Freddy Stream Studio (matching AURA test build)

1. Open Freddy Studio with SteelSeries Sonar closed if using this dedicated VB-Audio route. Back up your audio profile first. Choose the supported Universal Mix / Routing configuration rather than a Sonar-managed or duplicate direct route. Older versions may not provide the capture/mix controls described here.
2. In Routing, assign each detected recording endpoint to the corresponding channel using the table. If the panel presents only an application playback/session selector, that is volume control, not a PCM capture route; do not treat it as a mixed audio output. Use the supported and verified capture branch only. Select your physical microphone in Mic; enable capture deliberately.
3. Select your physical headphones as Personal monitor output 1 and speakers as output 2, when available. Switch using the Headphones/Speakers rocker. Select Hi-Fi Cable Input as stream playback output. Never capture Hi-Fi Cable Output back into a Freddy input channel, and never monitor into one of the source cables.
4. Start with the supported route bypassed or disabled and monitor its verified status. Once the endpoints have been checked, enable the owned route and adjust Personal and Stream gains separately; for example, keep Discord Personal on and Stream off when you do not want viewers to hear it. Only active, verified supported branches carry Freddy DSP; noise attenuation, EQ and other effects cannot process every third-party audio path. Use low starting levels and avoid clipping. Do not route the same audio through native and owned paths simultaneously.
5. Play one source at a time; confirm its channel meter, headphone sound, and stream meter. Test the Personal/Stream toggles, source trims, microphone and soundboard before streaming. For the built-in soundboard use only its supported output route; if it is already mixed internally, do not also loop it through D. If the app cannot select or verify a cable endpoint, stop and report the build/device details rather than claiming routing works.

### 4. OBS Studio / TikTok LIVE Studio

- In OBS, set the audio sample rate to 48 kHz when supported. Add **Sources > + > Audio Input Capture**, name it Freddy Stream Mix, and choose **Hi-Fi Cable Output**.
- In **Settings > Audio**, disable duplicate global Desktop Audio and Mic/Aux captures **only when** the Freddy mix already contains those sources. Remove or disable any duplicate scene capture. In **Advanced Audio Properties**, set the Freddy Stream Mix source's audio monitoring to **Monitor Off**; listen through Freddy's physical monitor instead. Keep the mix on the desired OBS audio track.
- In TikTok LIVE Studio, select **Hi-Fi Cable Output** as the audio input source if the client offers it. Disable duplicate desktop/mic captures only if the combined stream mix contains them. The exact controls may differ between client versions.
- Record a 30-second private test, then listen back to verify every source and ensure Personal-only audio is absent from the recording. Do not go live until the test sounds right.

### 5. Hi-Fi Cable and ASIO Bridge

Hi-Fi Cable can be used as an ordinary virtual playback/recording pair. **ASIO Bridge is not necessary** for this Windows/OBS workflow. Keep it closed/disabled unless you intentionally need to connect Hi-Fi Cable to a compatible ASIO hardware interface. ASIO Bridge is a separate routing mode; Freddy's current native ASIO compatibility is not certified. Avoid two programs trying to claim the same hardware exclusively.

| Symptom | First thing to check |
| --- | --- |
| No app audio | Confirm the app is playing and Windows has the correct cable Input; check the matching Output meter and verify the Freddy route. |
| No stream sound | Confirm Freddy renders to Hi-Fi Cable Input and streaming software captures Hi-Fi Cable Output. |
| Crackling or incorrect speed | Match Hi-Fi Cable Input/Output sample rates, close competing exclusive audio apps and check stereo format. |
| Echo or doubled sound | Check Windows Listen, duplicate OBS sources, direct/native routes and monitor settings. |
| Mic is silent | Verify the physical mic and Windows microphone privacy permission, then the mapped Freddy branch. |
| No Universal Mix capture controls | The installed build may only provide app/session volume controls. Use supported direct Windows endpoints and [OBS application audio capture](https://obsproject.com/kb/application-audio-capture-guide) until actual mixing has been verified. |

For rollback, stop Freddy's owned capture/monitor routes, restore application outputs and Windows defaults to their previous physical devices, and reopen the apps. If removing a cable, use VB-Audio's official uninstall method; do not manually delete unrelated audio drivers. This Windows guide does not apply to the native Linux PipeWire/PulseAudio route.

**External references:** [Microsoft Windows per-app audio troubleshooting](https://support.microsoft.com/en-us/windows/hardware/audio/fix-app-audio-not-working-while-system-sounds-work-in-windows) · [OBS audio sources](https://obsproject.com/kb/audio-sources/) · [OBS audio mixer guide](https://obsproject.com/kb/audio-mixer-guide/).

## Build from source

Use a clean Windows x64 machine with Python 3.11.9 and official NSIS 3.10 for the current candidate build:

```powershell
./packaging/build.ps1 -SmokeTest
```

The script verifies the SHA-256 of the official Python embedded runtime ZIP, installs exact SHA-256-pinned Windows wheels from `requirements-win-x64.lock`, checks imports and runs a basic offscreen UI smoke test, then builds `dist/Freddy-Stream-Studio-Source-Candidate.exe`. It requires a clean staging folder. The manual Windows workflow is included under `.github/workflows`; it does not sign or publish. The original runtime version is kept for source recovery compatibility, pending a supported runtime migration and tests.

A private Windows CI candidate build succeeded before public-source preparation. No hardware or clean-machine installation claim is made. A fresh build on this public source commit is required for any future signing request.

### Test installation and removal

Close the existing Freddy Stream Studio before testing. Save a private copy of `%LOCALAPPDATA%/JRStreamStudio` first. The installer uses a fixed per-user source-candidate folder; re-running it refreshes packaged files. It creates a Start menu shortcut and an explicit uninstaller. Profiles and imported audio are preserved separately. The candidate intentionally supports neither a custom installation path nor automatic startup and must not run simultaneously with a production installation.

### Verification status

Passed: private Windows candidate build, runtime import/basic GUI checks; separate Qt fixtures verified six faders, independent application controls, endpoint isolation, master gain calculations and simulated Sonar membership following. Snapshot validation tests rejected malformed/extra/duplicate paths and invalid product/source syntax. All 99 credited files and all 72 default sound paths verified.

Pending: physical Windows installation/repair/removal, real audio playback, microphones, MIDI hardware, speech and Sonar with/without GG; maintained dependency migration; final release review, SignPath approval and signing. No Windows audio driver is included. These gates are not satisfied by compiling the installer alone.

## Privacy, security and licensing

- [Privacy and local data](PRIVACY.md)
- [Security policy](SECURITY.md)
- [Build and signing policy](SIGNING.md)
- [MIT licence](LICENSE) for Freddy-owned code and documentation only; [third-party notices and asset terms](NOTICE.md).

[Support Freddy Software on Ko-fi](https://ko-fi.com/freddyai). Donations are optional.


## Earlier application routing testing preview

[Download the Windows installer, Windows updater ZIP or Linux DEB](https://github.com/softwarefreddy/Freddy-Stream-Studio-Source/releases/tag/routing-preview.2), or [test the Complete installers](https://github.com/softwarefreddy/softwarefreddy/releases/tag/routing-preview.2). This archived prerelease is superseded by Version 1 above. Windows native automatic routing is verified only on build 26300.10251; other builds use guided routing. Linux physical audio and complete installer testing remain pending. Live routing requires separate opt-in and confirmation before exposing new audio to stream.
