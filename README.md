# Freddy Stream Studio

**A practical audio workspace for streamers, creators and gamers.**

Freddy Stream Studio puts your mixer, app levels, soundboard, MIDI mapping and audio-reactive visuals into one desktop application. It is independently developed in British Columbia, Canada, and the core mixer can be used without a Freddy AI server.

[Website](https://freddysoftware.com/) · [Download the public previews](https://github.com/softwarefreddy/softwarefreddy#downloads) · [Watch the Resource Monitor demo](https://youtu.be/_PB37xPR0_8) · [Support Freddy](https://ko-fi.com/freddyai)

![Illustrated six-channel mixer, app controls, MIDI, soundboard and resources](freddy-stream-studio-overview.svg)

## Downloads for everyday testing

The main Freddy Software hub hosts the current public previews, release notes and checksums. This repository is for reviewing and building the Windows source candidate; it does not represent the exact same release or a hardware-certified build.

| Platform | Latest public preview |
| --- | --- |
| Windows x64 | [Freddy Stream Studio installer](https://github.com/softwarefreddy/softwarefreddy/releases/download/v1.0.0-preview.6/Freddy-Stream-Studio-Setup.exe) |
| Linux amd64 | [Freddy Stream Studio DEB](https://github.com/softwarefreddy/softwarefreddy/releases/download/v1.0.0-preview.6/Freddy-Stream-Studio.deb) |
| Windows update | [Studio update ZIP](https://github.com/softwarefreddy/softwarefreddy/releases/download/v1.0.0-preview.6/Freddy-Stream-Studio-Windows-Update.zip) (compatible Update Centre) |

[Release notes](https://github.com/softwarefreddy/softwarefreddy/releases/tag/v1.0.0-preview.6) · [SHA-256 checksums](https://github.com/softwarefreddy/softwarefreddy/releases/download/v1.0.0-preview.6/SHA256SUMS.txt). Windows installers are unsigned. Follow the [installation guide](https://github.com/softwarefreddy/softwarefreddy#getting-started); keep Windows security protections enabled. Linux uses PipeWire/PulseAudio and does not require Sonar.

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
