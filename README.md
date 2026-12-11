# Plox Releases

Builds of Plox, a home media server and the apps that stream and play its movies and TV shows.
Download them from [Releases](../../releases); [CHANGELOG.md](CHANGELOG.md) lists what changed in
each version.

| File&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | For |
|---|---|
| `Plox-<version>-windows-x64.zip` | Windows 10/11: unzip and run `plox_slint.exe` |
| `Plox-<version>-macos-arm64.zip` | macOS on Apple silicon: `plox_slint.app` |
| `Plox-<version>-android-arm64.apk` | Android phones and tablets |
| `Plox-<version>-ios-arm64.ipa` | iPhone and iPad, signed ad hoc: install with a sideloading tool |

A client and its server must speak the same protocol: when a release says both must be updated,
update the server too. `SHA256SUMS` in each release holds the files' checksums.

The source code is not public. These files are published automatically by the build.
