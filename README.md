<p align="center">
  <img width="640" alt="PS5RPK • PS5 Remote Play Kishi. A glowing gamepad in a forest." src="android/app/src/main/res/drawable-xhdpi/banner.png">
</p>

# PS5RPK

**PS5 Remote Play Kishi** is an unofficial Android client for playing your PS5 with a Razer Kishi V2. Start a stream, plug in the controller, and the app looks for it while you play. You can test the buttons and sticks before linking a console.

I started this personal project to play on a Galaxy S21 Ultra. Sometimes the picture arrived before Android detected my USB controller. I wanted to keep the session running while I reconnected the Kishi, and to see exactly which inputs the phone received. That led to the recovery logic, controller report and per-device preset in this fork.

— Nafis Haider

[Install and pair](docs/INSTALL.md) · [Build from source](docs/BUILD.md) · [How it works](docs/ARCHITECTURE.md) · [Release notes](CHANGELOG.md)

## Get playing

1. Open **Releases** on this repository and download the signed `arm64.apk` asset. The 0.3.0 build targets ARM64 Android devices running Android 7.0 or newer. If no binary is published, follow the [build guide](docs/BUILD.md).
2. Install PS5RPK. Plug the Kishi directly into USB-C. In **Settings → Controllers**, choose the device, apply the **Kishi V2 preset**, then select **Test the controller**.
3. On PS5, enable **Settings → System → Remote Play → Enable Remote Play**. On the same home network, select the console in PS5RPK and use **Link Device** on PS5 when prompted.
4. Start the session. Hold **LB + RB + Menu + View** together with the standard mapping to open the stream menu.

Already using Kishi Remote Ultra? PS5RPK installs alongside it. [Move your console pairing](docs/INSTALL.md#move-an-existing-pairing) before removing the old app.

## What this fork adds

| When you need to… | What PS5RPK does |
| --- | --- |
| Reconnect a controller | Checks on connection, resume and Android device events. A periodic scan catches missed events and releases stale input. |
| Fix drift or missing buttons | Offers a 6% radial dead zone preset per device, live axis measurements and a copyable button history. |
| Reach console controls | Provides PS and touchpad click actions in the session menu. |
| Tune picture quality | Starts with a 1080p60 H.265 request at 35 Mbps, adjustable sharpening and optional upscaling. |
| Navigate with a controller | Uses a dark forest backdrop, luminous focus states and a matching gamepad icon. The artwork stays out of the video. |

**Limits** · Stream quality depends on the console, decoder and network. The 120 Hz phone display can show a 60 fps stream. PS5RPK does not generate extra frames. Android must expose the controller as an input device. M1 and M2 may mirror other keys.

## Engineering

The Android app uses **Kotlin**, XML layouts, Room and Android input APIs. **JNI** connects the app to the native **Chiaki** streaming engine. **MediaCodec** handles video decoding and **OpenGL ES** runs the image effects. Gradle, CMake and the Android NDK build a standalone ARM64 APK.

- [Controller session logic](android/app/src/main/java/app/ps5rpk/client/session/StreamInput.kt)
- [Controller tools and preferences](android/app/src/main/java/app/ps5rpk/client/settings)
- [Android native bridge](android/app/src/main/cpp) and [streaming engine](lib)
- [Automated checks and device test plan](docs/BUILD.md#verification)

**Release status** · 0.3.0 is a preview. The desktop checks cover simulated controller changes, axis measurements, shader compilation and package contents. Real PS5, Kishi and phone testing is still needed for this version.

## Origins and licence

PS5RPK is a modified Android fork of [Momiji by Yazan Jarrar](https://github.com/yazanj082/momiji), built on [Chiaki by Florian Märkl](https://github.com/thestr4ng3r/chiaki) and its successors. These projects provide the foundations for console discovery, registration, streaming and Android playback. See the [credits and source history](CREDITS.md) for the pinned base and contributors.

Distributed under [GNU AGPL v3 with the upstream OpenSSL permission](LICENSES/AGPL-3.0-only-OpenSSL.txt). Third-party components retain their own licences. PS5RPK is independent of Sony Interactive Entertainment and Razer. No official Remote Play app or installer is included.

[App icon](branding/PS5RPK-Logo.png) · [Forest artwork](branding/PS5RPK-Forest.png) · [Privacy](PRIVACY.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Publishing a release](docs/RELEASE.md)
