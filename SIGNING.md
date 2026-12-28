# Release and signing policy

## Current status

Source-only publication is for build transparency and external review. The original release remains separate. A private Windows CI build has successfully compiled the source candidate, but physical Windows installation, upgrade, uninstallation, voice/audio hardware, Sonar and MIDI controller tests have not yet been independently completed. The candidate is not signed. A code-signing provider has not approved or signed these files simply because this source is public.

## Candidate build

1. Check out an immutable reviewed commit on a clean Windows x64 build environment. Use Python 3.11.9 and official NSIS 3.10 to reproduce the current candidate; plan and test a maintained runtime migration before public binary signing.
2. Run `./packaging/build.ps1 -SmokeTest`. It verifies the official embedded Python ZIP SHA-256, installs exact hash-locked wheels and checks imports and a basic offscreen GUI construction before compiling `dist/Freddy-Stream-Studio-Source-Candidate.exe`.
3. The manual GitHub workflow can be invoked by a maintainer. It is bounded to 20 minutes, uses read-only repository access and short-lived artifacts. It does not publish Releases, use signing credentials or sign the executable. The public build should be repeated on the published reviewed commit before signing.
4. Review source changes, licences, artifact layout and checksums. Test in a disposable Windows profile first, then verify physical audio/mic/MIDI/Sonar and backup/persistence behaviours. Keep the existing stable download unchanged until explicit release approval.

## Future signing

Submit the public source project for the signing provider's eligibility review. Configure only the provider-approved build-to-sign integration and exact allowed artifact definitions. Do not sign arbitrary uploads, installer wrappers around opaque legacy binaries, or mutable user-provided update ZIPs. Signing credentials must be managed by the provider; use narrowly scoped permissions and protect release branches. A successful signature requires verification of the final file's publisher and chain on clean Windows. Publish approved signed artifacts to GitHub Releases only after explicit release validation.

Authenticode application signing does **not** automatically certify or approve a Windows kernel-mode audio driver. A future Freddy audio driver requires its own source engineering, supported Windows driver signing and any applicable Microsoft validation. Do not disable driver-signature enforcement or other platform protections. No driver is included here.
