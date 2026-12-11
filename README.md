# Aisha

Aisha turns an Android phone into a working development machine: a code editor, a Git client, a
Termux-based Linux terminal and an AI chat that can drive all of them — with several coding agents
side by side and a voice assistant that keeps track of what each of them is doing.

Everything runs on the phone. There is no account, no server of ours and no telemetry.

## What it does

**Editor and projects.** Browse and edit a project's files, search in it, and run the project's
commands from the built-in terminal.

**AI chat with the agents you already use.** One chat screen for Claude Code, Antigravity,
OpenCode, Codex and DeepSeek Harness, each with its own models and permission mode. Chats keep
their history, can be forked, and show live progress while an agent works.

**Aisha, the voice assistant.** Say *"Hey Aisha"* (or open the orb, the Quick Settings tile, the
launcher shortcut or a headset button) and talk. Aisha answers out loud, and it can act: start a
task, answer an approval, switch screens, open a project, send a message to another chat. In voice
mode everything the user should hear is spoken; in a text chat Aisha replies in normal text.

**All-agent overview.** Ask *"what is going on?"* and Aisha reads every agent's chats in one go —
what is running, what waits for an approval or an answer, what was touched last — and tells you
what is happening, what is stuck and what to do next. It can also start a mission and let a team of
sub-agents work through it in their own chats.

**Git.** Clone, commit, push, pull, branch, view diffs and open pull requests without leaving the
app.

**Linux terminal.** A full Termux terminal, plus an optional Ubuntu 24.04 chroot (`-chroot` build)
with the usual toolchains for heavier builds.

**Automation and device control.** Scripts and mini apps can drive the phone through ADB,
Shizuku or root — tapping, typing, reading the screen, taking screenshots.

**Mini apps and plugins.** A small HTML/CSS/JS app SDK (`Aisha.*` APIs) and a plugin SDK with
documentation in `mini_app_docs/` and `extensions/`.

## Install

Download the APK for your device from the [Releases](../../releases) page:

| File | For |
| --- | --- |
| `Aisha-v<version>.apk` | Most phones (arm64) |
| `Aisha-v<version>-chroot.apk` | arm64 phones that want the Ubuntu chroot build |
| `Aisha-v<version>-x86_64.apk` | x86_64 devices (emulators, Intel/AMD Chromebooks) |

Android 7.0 (API 24) or newer. The APKs are signed with the release key, so a newer build installs
over an older one and keeps all data. The app checks for updates itself.

A debug build uses a different package name (`ai.antidev`) and installs next to the release app.

## Build from source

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
A release build reads `version.json`; building from source needs no signing secret, the release
pipeline does (see `.github/workflows/release.yml`).

## Repository layout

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

## License

GNU General Public License v3.0 — see [LICENSE](LICENSE).

Aisha is built on the open-source AntiGem project (https://github.com/antigem/antigem), also
GPLv3. That license and this attribution stay with the source, as GPLv3 requires.
