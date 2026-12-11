# Plox Releases

Builds of the Plox client apps, which connect to a Plox server to browse, stream, download and
play its movies and TV shows. Download them from [Releases](../../releases);
[CHANGELOG.md](CHANGELOG.md) lists what changed in each version.

Every file here is a client: none of them is the server, and nothing here runs one. To use the
apps you need an account on a Plox server, from that server's administrator.

| File&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | For |
|---|---|
| `Plox-<version>-windows-x64.zip` | Windows 10/11: unzip and run `plox_slint.exe` |
| `Plox-<version>-macos-arm64.zip` | macOS on Apple silicon: `plox_slint.app` |
| `Plox-<version>-android-arm64.apk` | Android phones and tablets |
| `Plox-<version>-ios-arm64.ipa` | iPhone and iPad, signed ad hoc: install with a sideloading tool |

A client and its server must speak the same protocol: when a release says both must be updated,
the server needs updating too, or the app will say so when it connects. `SHA256SUMS` in each
release holds the files' checksums.

## The server

The Plox server and its tools are not published here. Send inquiries about them to
[gotthorm@gmail.com](mailto:gotthorm@gmail.com).

The source code is not public. These files are published automatically by the build.
