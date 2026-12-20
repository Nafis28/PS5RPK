# Inside PS5RPK

## Streaming pipeline

```mermaid
flowchart TD
    A[USB gamepad] --> B[Android InputManager]
    B --> C[StreamActivity and StreamInput]
    C --> D[JNI and native Chiaki session]
    D -->|Input| E[PS5]
    E -->|Audio and video| D
    D --> F[MediaCodec]
    D --> G[Audio playback]
    F --> H[OpenGL ES effects when enabled]
    H --> I[Android display]
```

The Android front end discovers and registers consoles and stores registered hosts locally. [The JNI layer](../android/app/src/main/cpp) passes controller state to [the native library](../lib). Chiaki symbols remain intact for compatibility. The app and JNI namespace use `app.ps5rpk.client`. The legacy settings format allows previous pairing exports to be read.

## Why scan more than once?

[StreamActivity](../android/app/src/main/java/app/ps5rpk/client/stream/StreamActivity.kt) starts a check on session connection or resume. It listens for Android input device events and schedules another check after 350 ms. It then checks once per second without a pad and every three seconds with one. Pausing stops the timer and releases input.

[StreamInput](../android/app/src/main/java/app/ps5rpk/client/session/StreamInput.kt) keeps the active pad if present. When selecting a replacement it prefers a Kishi, prepares the profile and axis layout, and sends state. A lost controller must release held inputs so a character cannot keep walking after unplugging.

This solves a timing issue when Android exposes the pad after a session starts. The app cannot power a disconnected USB device or create independent buttons that firmware maps to an existing key.

## Rendering and interface

Ultra requests 1920 × 1080 at 60 fps with H.265 and a 35,000 kbps target. The settings and effect shader allow sharpening within the gradients pass. SGSR upscaling runs on eligible OpenGL ES 3.1 devices when the target surface is larger than the source. A higher display refresh rate does not increase the console frame rate.

The [home layout](../android/app/src/main/res/layout/activity_main.xml) uses a low-opacity woodland background. On screens with at least 680 dp of available height, a scrollable 146 dp header shows the illustrated tree. Short screens prioritise console controls. [Material colours](../android/app/src/main/res/values/colors.xml) use lime for primary actions, mint for secondary actions and pale text on deep green. The gameplay surface has no decorative forest overlay.
