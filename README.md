# Aisha

An Android coding environment: a code editor, an integrated AI chat, a Git client and a full
Termux-based Linux terminal, so a whole project can be built on the phone.

This repository is the source code. There is no marketing site, no screenshots and no branding here —
just the code and the files it needs.

## What is in here

| Path | What it is |
| --- | --- |
| `app/` | The Android app (Kotlin, Jetpack Compose) |
| `agy_ide_bridge/` | The Go bridge the app runs (IDE/agent server, MCP, browser control) |
| `netcap/` | The network interceptor engine (Go) |
| `termux-am/`, `termux-terminal-emulator/` | Termux build submodules (git submodules) |
| `extensions/`, `extension_docs/` | Plugin/extension SDK and its documentation |
| `mini_app_docs/` | Mini app SDK documentation |
| `proto_generator/` | Protocol/gRPC code generator |
| `scripts/` | Build and release scripts |
| `docs/`, `user_docs/` | Project and user documentation |

## Build

Requirements:

- JDK 21
- Android SDK (compileSdk 37) and an installed NDK
- Go 1.26.5
- Git

```bash
# the two Termux build submodules are needed by the Gradle build
git submodule update --init --depth 1 termux-am termux-terminal-emulator

# debug APK (installs next to the release app, package ai.antidev)
./gradlew :app:assembleDebug

# release APK (arm64)
./gradlew :app:assembleRelease
```

`scripts/build_all_apks.sh` packages the APKs into `output/` (`--release`, `--chroot`, `--x86_64`).
The release build reads `version.json`; a build from source needs no signing secret, a release
pipeline does (see `.github/workflows/release.yml`).

## License

GNU General Public License v3.0 — see [LICENSE](LICENSE).

The code is based on the AntiGem project (https://github.com/antigem/antigem), GPLv3. The license
and this attribution stay with the source.
