<p align="center">
  <img width="640" alt="PS5RPK • PS5 Remote Play Kishi." src="android/app/src/main/res/drawable-xhdpi/banner.png">
</p>


Disclaimer: This project is developed solely for educational, research, and learning purposes and is not intended for commercial use.


# PS5RPK

**PS5 Remote Play Kishi** is an unofficial Android client for playing your PS5 with a Razer Kishi V2 or V3. Start a stream, plug in the controller, and the app looks for it while you play. You can test the buttons and sticks before linking a console.

I started this personal project to play on a Galaxy S21 Ultra. Sometimes the picture arrived before Android detected my USB controller. I wanted to keep the session running while I reconnected the Kishi, and to see exactly which inputs the phone received. That led to the recovery logic, controller report and per-device preset in this fork.

— Nafis Haider

[Install and pair](docs/INSTALL.md) · [Build from source](docs/BUILD.md) · [How it works](docs/ARCHITECTURE.md) · [Release notes](CHANGELOG.md)

## Install on Android

**[Download PS5RPK 0.3.0 for Android (APK)](https://github.com/Nafis28/PS5RPK/raw/67620a0ec36dfd2765d2a06aba8e87dc59061230/PS5RPK-0.3.0-arm64.apk)** · Preview · ARM64 · Android 7.0 or newer

1. Open the download link on your phone and save `PS5RPK-0.3.0-arm64.apk`. You only need the APK to play.
2. Open **Files** (or **My Files** on Samsung) → **Downloads** and tap the APK.
3. If Android asks for permission, tap **Settings**, enable **Allow from this source** for the app opening the APK, then return to the installer.
4. Tap **Install**. If you enabled the permission above, turn it off again after installation. Open **PS5RPK**.

If Android reports an invalid package, check that the download finished and your device supports `arm64-v8a`. See the [installation guide](docs/INSTALL.md) for more help.

## Connect your Kishi and PS5

1. Plug the Kishi into USB-C. In PS5RPK, open **Settings → Controllers**, select the device and choose **Test the controller**. For a Kishi V2, you can apply the **Kishi V2 preset** first.
2. Connect your phone and PS5 to the same home network. On PS5, go to **Settings → System → Remote Play** and turn on **Enable Remote Play**.
3. Select your console in PS5RPK. Follow the account prompts, then choose **Link Device** on the PS5 and enter the displayed code in PS5RPK. Your PSN Online ID (gamer tag) is different from the Account ID.
4. Select the paired console to play. With the standard mapping, hold **LB + RB + Menu + View** together to open the stream menu.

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


