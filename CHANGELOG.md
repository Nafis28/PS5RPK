# Release notes

## 0.3.0 · 20 December 2026 · Preview

- Renamed the Android client and project to **PS5RPK — PS5 Remote Play Kishi**. The release ID is `app.ps5rpk.client` and the development ID adds `.dev`.
- Added a glowing gamepad icon, woodland header, dark console cards, lime actions and mint accents. The tall header collapses on short screens.
- Preserved the earlier console export format. See [migration steps](docs/INSTALL.md#move-an-existing-pairing). Controller settings need to be applied again.
- Added pinned native source archives, build helpers, verification scripts and a GitHub Actions build.

This preview targets ARM64. Physical Kishi V2, S21 Ultra and PS5 validation remains open.

## 0.2.0 · Kishi Remote Ultra

Added the 1080p60 Ultra profile, adjustable sharpening and automatic controller scans on connection, resume and hot-plug changes.

## 0.1.x · Kishi Remote

Added a Kishi V2 preset, controller report and session menu touchpad click. Changed ARM64 packaging to avoid a test-only installation.
