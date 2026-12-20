# Build PS5RPK

Start in the directory containing `README.md`, `android`, `tools` and `vendor`. Keep the directory path short. The release build environment is Linux x86-64. Windows instructions use native PowerShell and have not been verified on Windows. GitHub Actions provides a Linux alternative.

## Toolchain

| Component | Version or location |
| --- | --- |
| Java | JDK 17, set `JAVA_HOME` and put its bin directory on PATH |
| Android | SDK Platform 36, Build Tools 35.0.0, platform-tools and command-line tools |
| Native | NDK 26.1.10909125 and CMake 3.22.1 from SDK Manager |
| Code generation | Python 3.12, pip, [protoc](https://github.com/protocolbuffers/protobuf/releases/tag/v25.5) 25.5 on PATH and `protobuf==4.25.5` installed below |
| JVM build | Included Gradle 8.11.1 wrapper, Android Gradle Plugin 8.10.1 and Kotlin 1.9.22 |

In Android Studio go to **SDK Manager → SDK Tools → Show Package Details** to select the exact NDK, CMake and Build Tools versions. Install API 36 under SDK Platforms. Set `ANDROID_HOME` to the SDK location. With command-line tools installed you can also run the following in Bash or PowerShell with `sdkmanager` on PATH. Review any licence prompts.

```sh
sdkmanager "platforms;android-36" "platform-tools" "build-tools;35.0.0" "ndk;26.1.10909125" "cmake;3.22.1"
```

## Windows PowerShell

Extract to a path such as `C:\src\PS5RPK`. Set `JAVA_HOME` to your JDK 17 directory. Extract the Windows protoc distribution and put its `bin` directory on PATH. Adjust the SDK location if needed.

```powershell
Set-Location C:\src\PS5RPK
$env:ANDROID_HOME = "$env:LOCALAPPDATA\Android\Sdk"
$env:Path = "$env:JAVA_HOME\bin;$env:ANDROID_HOME\platform-tools;$env:Path"
java -version
protoc --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tools\check.py
.\.venv\Scripts\python.exe tools\build.py
```

If CMake cannot find Python, add `$PWD\.venv\Scripts` to the start of PATH and reopen Android Studio. If Windows reports a path length error, shorten the checkout path or use the included Linux workflow.

## Linux

Install JDK 17, Python 3.12 with venv, and the Linux protoc distribution. Make sure `java -version` and `protoc --version` report the expected tools.

```bash
export ANDROID_HOME="$HOME/Android/Sdk"
export PATH="$ANDROID_HOME/platform-tools:$JAVA_HOME/bin:$PATH"
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python tools/check.py
python tools/build.py
```

`tools/build.py` validates the eight native source archives, extracts them and runs the wrapper in `android`. Gradle needs internet access for its distribution, plugins and Maven packages on the first run. No Git submodule checkout is required. For Android Studio, run `python tools/prepare.py` first, open the **android** directory and choose **fdroidDebug**.

## Run on the phone

1. Enable developer options and USB debugging on a phone you control. Connect it by a data cable and accept the computer fingerprint on the phone.
2. Check `adb devices`. With one authorised phone attached, run `python tools/build.py --install` using the virtual environment. On Windows substitute `.\.venv\Scripts\python.exe` for `python`.
3. Open PS5RPK from the launcher. Disconnect the USB cable and insert the Kishi. Follow [Install and pair](INSTALL.md). Turn off USB debugging when finished.

| Variant | Application ID | Output under `android/app/build/outputs/apk/fdroid/` |
| --- | --- | --- |
| `python tools/build.py` | `app.ps5rpk.client.dev` | `debug/app-fdroid-debug.apk` |
| `python tools/build.py --release` | `app.ps5rpk.client` | `release/app-fdroid-release-unsigned.apk` |

The developer build uses a local debug key. The release build is unsigned; sign it with your own key before installing or distributing it. The fdroid flavour builds an APK and does not imply a store listing.

For direct Gradle use, run `python tools/prepare.py` in the root, then `cd android` and `bash gradlew --max-workers=4 assembleFdroidRelease` or `.\gradlew.bat --max-workers=4 assembleFdroidRelease`. The ABI filter is set in the project. Avoid injected Android Studio ABI flags that can produce a test-only package.

## Verification

From the repository root run `python tools/check.py` to validate XML, app identity, JNI package and archived source checksums. For a signed release, pass `--apk PATH_TO_APK --build-tools PATH_TO_SDK/build-tools/35.0.0`.

For controller simulations, install Kotlin CLI and run these commands from the project root in Bash. The test generator reads the actual sync method and creates an ignored Kotlin harness with simulated devices.

```bash
python kishi-tests/padtest.py
kotlinc PadCheck.kt android/app/src/main/java/app/ps5rpk/client/settings/Extent.kt kishi-tests/ExtentCheck.kt -include-runtime -d /tmp/pad-check.jar
java -cp /tmp/pad-check.jar PadCheckKt
java -cp /tmp/pad-check.jar app.ps5rpk.client.settings.ExtentCheckKt
```

On Linux with Mesa EGL and GLES installed, run `python kishi-tests/check-shaders.py`. This checks shader compilation and linking. It does not measure latency or GPU load on a phone.

### Device acceptance checklist

- Check the icon on a circular launcher mask, then inspect home and settings in both orientations and with large text.
- Test sticks, triggers, diagonals, Menu/View, M1 and M2 in the controller test dialog.
- Start one stream with the Kishi attached and another with it attached after the first frame.
- In a single-player game, disconnect while holding a stick or button. Verify input clears, then reattach, background and resume.
- Confirm sound, video, menu hotkey and touchpad click. Compare Ultra and Sharp after reconnecting. Record phone, Android version, network and any dropped frames without private console details.

## Dependency maintenance

[The source manifest](../vendor/sources.json) records upstream URLs, commits and SHA-256 values. Working copies are ignored by Git. If the source revision changes, move the affected expanded directory aside, update its archive and manifest together, and run `python tools/prepare.py` again. The marker records the extracted archive version. Local edits to expanded files are not archived automatically.
