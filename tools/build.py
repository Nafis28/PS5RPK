"""Build PS5RPK with the Android SDK and the checked-in Gradle wrapper."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

from prepare import ROOT, prepare


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", action="store_true", help="produce an unsigned release for signing")
    parser.add_argument("--install", action="store_true", help="install the developer build over adb")
    args = parser.parse_args()
    if args.release and args.install:
        parser.error("Release builds must be signed before installation.")
    sdk = os.getenv("ANDROID_HOME") or os.getenv("ANDROID_SDK_ROOT")
    if not sdk:
        parser.error("Set ANDROID_HOME to your Android SDK directory.")
    os.environ["ANDROID_HOME"] = sdk
    os.environ["PATH"] = os.pathsep.join([str(Path(sys.executable).parent), str(Path(sdk)/"platform-tools"), os.environ["PATH"]])
    for exe in (["java", "protoc"] + (["adb"] if args.install else [])):
        if not shutil.which(exe):
            parser.error(f"Missing {exe}. See docs/BUILD.md.")
    try:
        import google.protobuf
    except ImportError:
        parser.error("Install protobuf in the current Python environment with python -m pip install -r requirements.txt")
    prepare()
    variant = "release" if args.release else "debug"
    gradle = ["cmd.exe", "/c", "gradlew.bat"] if os.name == "nt" else ["bash", "gradlew"]
    subprocess.run(gradle + ["--max-workers=4", "assembleFdroid" + variant.title()], check=True, cwd=ROOT / "android")
    out = ROOT / "android/app/build/outputs/apk/fdroid" / variant
    apk = out / ("app-fdroid-release-unsigned.apk" if args.release else "app-fdroid-debug.apk")
    if not apk.is_file():
        raise SystemExit(f"Check the Gradle outputs in {out}")
    print("Built", apk)
    if args.install:
        subprocess.run(["adb", "install", "-r", str(apk)], check=True)


if __name__ == "__main__":
    main()
