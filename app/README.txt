FREDDY STREAM STUDIO — WINDOWS SOURCE CANDIDATE

Freddy Stream Studio is an independently developed Windows audio and streaming tool.
This candidate is built from source for review. It is not a signed or approved stable release.

GETTING STARTED
1. Close any other Freddy Stream Studio instance before opening this candidate.
2. In Audio Mixer, refresh devices and assign Windows-visible outputs/inputs. The six default channels are Game, Chat, Media, Aux, Stream Mix and Mic.
3. For each assigned playback channel, open Apps to view active Windows sessions. App mode supports separate source trim and software master volume. New sessions are discovered read-only until an explicit action.
4. Open Sound Library to browse the included sound effects and import your own authorised local files. 72 effects are mapped by default; 99 credited public-domain/CC0 effects are provided. No commercial music is bundled.
5. Connect a recognised standard MIDI input to learn fader and pad controls; hardware lighting support is specific to supported devices.
6. Optional: start SteelSeries GG and let Sonar initialise before launching Freddy. Sonar is an independent third-party app, not included and not needed for basic mixer operation. This candidate contains no Windows audio driver.
7. Voice commands, selected microphone analysis and linked Freddy AI are optional and must be explicitly activated or paired. Verify HTTPS network trust before pairing to a remote server.

LOCAL SETTINGS, UPDATES AND BACKUPS
The per-user profile and imported recordings are in %LOCALAPPDATA%/JRStreamStudio. Back up your own profile privately before testing. Do not share your profile or pairing credentials. The candidate installer uses a separate fixed program directory, but shares the existing Freddy profile. Re-running the installer refreshes its packaged files; uninstall leaves user data intact.
The Updates page can create and inspect local app-source snapshots. This candidate does not execute ZIP updates or restore executable program code from local snapshots. Use an official installer of the required version for program changes. SHA-256 checks integrity; it is not a publisher signature. This preserves security protections while a signed update path is reviewed.

LIMITATIONS
Physical Windows audio, microphones, MIDI, Sonar, installation, repair and uninstallation still require separate testing. Private Windows CI and simulated mixer tests passed. The candidate has not been signed. Existing downloads remain separate until a stable signed release is approved.

Optional project support: https://ko-fi.com/freddyai
Current downloads: https://github.com/softwarefreddy/softwarefreddy/releases
