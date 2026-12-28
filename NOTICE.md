# Licensing and acknowledgements

The MIT licence in `LICENSE` applies to **Freddy-owned application source code, packaging scripts, tests and project documentation**. It does not relicense third-party content or software merely because it is present in this repository or bundled into an installer.

## Project branding

Freddy Software retains rights in its name and branding. The original public project `app/logo.png`, `app/logo.ico`, `packaging/setup.ico` and sound pad artwork are retained for building this source. These project graphics are not offered under MIT; no trademark rights, endorsement or permission to misrepresent redistributed builds is granted by this repository. The name SteelSeries and its marks belong to their respective owners. SteelSeries GG/Sonar is optional, independent third-party software, not included or required. No affiliation or endorsement is claimed.

## Sound recordings

The `app/Freddy Ultimate Real Sound Pack` directory contains 99 short sound-effect recordings (95 public-domain and 4 CC0), with file-level provenance, credits, links, adaptation notes and SHA-256 values in `SOURCE CREDITS.json` and `.csv`. They remain under their respective original terms, not MIT. Thirty-one embedded recording assets in `app/studio.py` are duplicates of the documented sound pack and retain the same terms. The older, separately distributed WAV sound pack is not included. No commercial music is bundled. Users may import their own audio and are responsible for its permissions.

## Runtime and dependencies

The source archive does not vendor any Python runtime wheels or third-party binaries. The Windows source candidate build downloads the exact pinned CPython embedded archive and wheel versions specified by the build script and lockfile. Python is governed by the PSF licence; Qt/PySide6/shiboken6 and pygame have LGPL terms; other packages and bundled native components have separate terms. See `Notices/THIRD-PARTY.txt`, the respective licences in `Notices/`, and package metadata included in the built runtime. Qt and pygame remain separate, replaceable libraries. Binary distributors must preserve notices, meet corresponding-source obligations and respect all third-party licence terms. Project MIT terms do not supersede any of them.

Optional Vosk voice components are acquired only after a user action; no model or Vosk DLL is in this source repository. Their individual model and runtime licences apply separately.
