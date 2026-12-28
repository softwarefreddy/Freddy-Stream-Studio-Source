# Security policy

This repository exposes the Windows source candidate for review. It is not a declaration that a production release is certified, signed or hardware-tested.

## Reporting issues

Please report a vulnerability privately using the maintainer's GitHub security reporting feature if available. Otherwise open a minimal GitHub issue asking for a private contact; do not post exploit details, credentials, logs with real user identifiers, or private configuration files publicly. Include the affected source commit, operating system, reproduction context and safe diagnostic details. Do not test on third-party systems without permission.

## Current protections

- No application code ZIP executes or replaces installed program code in this candidate. The snapshot validator performs bounded, exact-entry inspection only; SHA-256 is an integrity check, not publisher authentication.
- Existing audio/mic permissions and optional remote capabilities must remain explicit. The companion uses validated HTTPS except explicit loopback and refuses redirects; its credential is local DPAPI-protected data.
- No unsigned driver service, kernel driver, protection-disabling command or driver-signing bypass is shipped. SteelSeries GG/Sonar is external and optional.
- A signed release must be built from reviewed source at an immutable commit using a controlled build and verified dependencies, with minimal workflow permissions and no secrets accessible to untrusted workflows. Never add a signing key or credential to this repository.
- Dependency updates, native Windows hardware validation and a separate audit of runtime licensing remain release gates. The source candidate currently matches the original Python 3.11.9/dependency set; review maintained runtime versions before signing public binaries.
