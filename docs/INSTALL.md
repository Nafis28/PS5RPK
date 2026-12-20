# Install, pair and play

## Android installation

1. Use an ARM64 phone or tablet running Android 7.0 or later. The intended setup is a Galaxy S21 Ultra with a USB-C Razer Kishi V2 and a PS5.
2. Download the signed `PS5RPK-0.3.0-arm64.apk` from the release you trust. Leave the source ZIP on your computer. If checksums are supplied, run `Get-FileHash .\PS5RPK-0.3.0-arm64.apk -Algorithm SHA256` in PowerShell and compare with the published value.
3. On Android open **My Files → Downloads**, tap the APK and choose **Install**. If Android requests permission to install unknown apps, grant it only to the file manager you are using and disable it afterwards.
4. Open **PS5RPK**. The first launch starts with its own storage. Keep the previous app until pairing and gameplay work.

## Move an existing pairing

1. In Kishi Remote Ultra, use **Settings → Export Settings**. Save the JSON in a private local folder.
2. In PS5RPK, choose **Settings → Import Settings** and select that JSON. Check your registered console and try connecting.
3. Reapply your controller preset and review video preferences. The export contains console registration keys and host details. It excludes per-device controller mappings and the separate away-from-home login. Delete the transfer file once verified. Never attach it to an issue.
4. If import is unavailable, follow the pairing steps below.

## Check the Kishi

Open **Settings → Controllers → your device**. Choose **Apply Kishi V2 preset** and confirm. This replaces overrides for that device. Take note of any previous custom mapping first. **Use the default settings** restores inherited defaults.

Select **Test the controller**. Move both sticks in circles, release them, try the triggers separately and together, and test D-pad diagonals. Press M1 and M2 last. The report shows what Android delivers. A duplicate or missing event may indicate a hardware mapping. **Copy report** uses the Android clipboard. Review it before sharing.

| Kishi with standard mapping | PS5 action |
| --- | --- |
| A / B / X / Y | Cross / Circle / Square / Triangle |
| LB / RB and LT / RT | L1 / R1 and L2 / R2 |
| View / Menu | Share or Create / Options |
| LB + RB + Menu + View held together | Stream menu with PS and touchpad click |

A touchpad click cannot perform a swipe.

## Pair a new console

1. Sign in on the PS5 with the profile you intend to use. Open **Settings → System → Remote Play** and turn on **Enable Remote Play**. Connect both devices to the same home network.
2. Open PS5RPK and select the discovered console. If discovery fails, check that the phone is outside a guest network and try the console's local IP address manually.
3. For the account step, enter your eight-byte PSN Account ID in Base64 if you already have it, or use the Sony sign-in flow. Encoding the visible Online ID or gamer tag produces the wrong value. Keep the sign-in link and codes private.
4. Choose **Link Device** on the PS5 and enter the current code in the app. If it expires, request a new one.
5. Select the registered console to start. Test at home before enabling **Play away from home**. See [privacy](../PRIVACY.md) for the extra network and sign-in behaviour.

## Tune the picture

Start with **Ultra** on a stable local connection. In stream settings, change the profile and reconnect to compare the same scene. The initial 35 Mbps target can use substantial mobile data. Check the separate away-from-home setting before streaming over mobile.

- **Stutter or audio gaps** — Try Sharp at 25 Mbps or Smooth. Connect the console by Ethernet if possible and use uncongested Wi-Fi.
- **Bright edges or grain** — Lower sharpening from 55%. Turning off Smooth gradients also disables this sharpening pass.
- **Heat or input lag** — Try disabling Super resolution and Smooth gradients. Upscaling needs OpenGL ES 3.1 and a surface larger than the stream.
- **No controller** — Reseat the phone without a thick case, then check the controller list. After Android detects the device, give the app a few seconds. Switch away and back to trigger another scan.
- **Invalid package** — Confirm the file is the complete signed ARM64 APK and the device supports `arm64-v8a`. A development, unsigned or damaged file may fail. An existing install with a different signing certificate cannot be updated in place. Export your pairing before considering removal.

For an exact installation error with USB debugging already authorised, use `adb install -r PS5RPK-0.3.0-arm64.apk`. Disable debugging when finished. Do not post device serials or registration details.
