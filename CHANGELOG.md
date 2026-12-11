# Changelog

What changed in each version of the Plox apps, newest first. Download the latest from
https://gotthorm.github.io/Plox-Releases/.

## [5.0.8] - 2026-12-11

- No changes to the apps.

## [5.0.7] - 2026-12-10

- The home screen shows Browse Movies before TV Shows.

## [5.0.6] - 2026-12-10

- No changes to the apps.

## [5.0.5] - 2026-12-10

- Android: the app is built optimised, as on the other platforms, so it is faster and its download
  is about 18 MB smaller.

## [5.0.4] - 2026-12-10

- No changes to the apps: a fix to the build's tests.

## [5.0.3] - 2026-12-09

- iOS app on Apple silicon Macs: sound now plays (5.0.1 stopped the crash but played silence).

## [5.0.2] - 2026-12-09

- macOS: the app keeps its data in `~/Library/Application Support/Plox`, so a downloaded app can
  save trusted servers and options.

## [5.0.1] - 2026-12-08

- iOS app on Apple silicon Macs: no longer crashes when playback starts.

## [5.0.0] - 2026-12-01

Clients and servers must both be updated (protocol 5).

- TV shows: a `tvshows` folder beside `movies`, one folder per show
  (`Show (Year)/Season 01/Show S01E02 - Title.mkv`). The server finds them on start and looks
  shows up on TMDB.
- Apps: show tiles, a TV Shows home row, a Movies / TV Shows toggle in the library, a show screen
  of seasons and episodes, and Continue Watching with each show's next episode. Cached episodes
  play in Offline Mode.
- Shows can be recommended (`tv1396` in `recommended.txt`).

## [4.0.0] - 2026-11-23

- `recommended.txt`: a bare number is now a database id; TMDB ids are written `tmdb603`. Update
  existing files.

## [3.13.0] - 2026-11-22

- Administrator accounts (`plox_usertool update NAME --admin yes`).

## [3.12.3] - 2026-11-22

- iOS: subtitles are drawn again.

## [3.12.2] - 2026-11-22

- iOS: subtitles get a font.

## [3.12.1] - 2026-11-22

- Android: subtitles get a font, so they show.

## [3.12.0] - 2026-11-22

- Recommended home row, from the server's `recommended.txt`.

## [3.11.0] - 2026-11-22

- Poster and synopsis overrides in the media folder's `overrides` folder.

## [3.10.0] - 2026-11-22

- Server: timestamped log lines, downloads logged as they start, pause and finish, a daily
  summary mail, and each request mailed.

## [3.9.0] - 2026-11-22

- Options > Request Feature.

## [3.8.0] - 2026-11-21

- iOS: AirPlay beside Chromecast.

## [3.7.1] - 2026-11-21

- Options > Request Media: look a movie up on TMDB and request it.

## [3.6.0] - 2026-11-21

- Available Offline home row, and Remove From Cache.

## [3.5.1] - 2026-11-21

- Details screen: the buttons share the bottom row beside the poster.

## [3.5.0] - 2026-11-21

- Layouts for small phones, tablets and desktop windows.

## [3.4.1] - 2026-11-20

- Faster downloads (larger socket buffers and stream window).

## [3.4.0] - 2026-11-20

- A size limit for the movie cache, and a tidier Options screen.

## [3.3.1] - 2026-11-20

- A download carries on after the phone locks.

## [3.3.0] - 2026-11-20

- Downloads that would fill the device are refused.

## [3.2.0] - 2026-11-19

- Options > Report a Bug.

## [3.1.0] - 2026-11-19

- Options shows each cache's size.

## [3.0.0] - 2026-11-19

- Filter the library by genre and minimum rating.

## [2.8.0] - 2026-11-19

- Library: an icon sort menu and a filter dialog.

## [2.7.2] - 2026-11-19

- Return to the Casting screen after reconnecting.

## [2.7.0] - 2026-11-18

- Cast movies to a Chromecast.

## [2.6.0] - 2026-11-18

- Server: serves movies to Chromecasts over HTTP (TCP port 1966).

## [2.5.2] - 2026-11-18

- Login screen: Forgot Password on its own row.

## [2.5.0] - 2026-11-18

- iOS: faster video playback (hardware decoding).

## [2.4.1] - 2026-11-16

- Marking a movie watched returns from its details screen.

## [2.4.0] - 2026-11-16

- Browse Movies is a scrollable row of every movie.

## [2.3.0] - 2026-11-16

- A home screen above the library: Continue Watching, Recently Added, Browse Movies.

## [2.2.0] - 2026-11-15

- Watched movies are checked in the library; Mark as Watched/Unwatched; Reset playback info.

## [2.1.0] - 2026-11-15

- A fast scroller with a letter label in the library.

## [2.0.0] - 2026-11-15

- Library entries whose file is gone from the server are marked, and can be deleted.

## [1.8.0] - 2026-11-08

- The download queue shows on the library screen.

## [1.7.0] - 2026-11-08

- Add to Cache downloads queue up, pausing during playback.

## [1.6.0] - 2026-11-08

- Add to Cache, and Offline Mode for cached movies.

## [1.5.0] - 2026-11-08

- Movie details are cached like posters.

## [1.4.0] - 2026-11-08

- Clear Cache.

## [1.3.0] - 2026-11-08

- Reconnect after a lost connection and return to the same screen.

## [1.2.0] - 2026-11-08

- Resume a movie where it was stopped.

## [1.1.0] - 2026-11-08

- Phones stay in portrait, and turn to landscape for playback.

## [1.0.0] - 2026-11-08

- A details screen (poster, runtime, rating, synopsis) before playing a movie.

## [0.13.0] - 2026-11-07

- WebP posters.

## [0.12.0] - 2026-11-06

- Posters live in a `posters` folder beside `movies`.

## [0.11.0] - 2026-11-04

- Account options split into pages, Log Out, and logging in with a saved login.

## [0.10.0] - 2026-11-02

- Playback fills the screen; other screens stay clear of the system bars.

## [0.9.0] - 2026-11-01

- iOS app (unsigned `.ipa`), with logins kept in the keychain.

## [0.5.0] - 2026-11-01

- Android remembers logins, encrypted with an Android Keystore key.

## [0.4.0] - 2026-11-01

- The app remembers the last server it connected to.

## [0.3.0] - 2026-11-01

- An app icon on every platform.

## [0.1.0] - 2026-11-01

The first versioned release: a server and apps for Windows, macOS,
Linux, Android and iOS. Movies stream over encrypted UDP and play while they download, with
posters and subtitles, logins, password recovery by e-mail, and a server that finds new movies
and looks them up on TMDB.
