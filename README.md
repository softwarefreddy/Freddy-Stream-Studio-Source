# Freddy Stream Studio

Freddy Stream Studio is an independently developed Windows audio and streaming application from Freddy Software, Canada. It gives streamers and creators a six-fader mixer, per-application volume controls, MIDI controller mapping, soundboard and visual effects in one place.

**This repository publishes the Windows source candidate for review.** It is not the stable download hub, is not signed, and does not represent a hardware-certified release. [Existing downloads](https://github.com/softwarefreddy/softwarefreddy/releases) remain separate.

## What it includes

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
