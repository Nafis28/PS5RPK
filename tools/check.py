"""Run repository checks and optional APK verification. No phone required."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--apk", type=Path)
parser.add_argument("--build-tools", type=Path)
args = parser.parse_args()
src = root / "android/app/src/main"
for f in [src/"AndroidManifest.xml", *src.glob("res/**/*.xml")]:
    ET.parse(f)
for dest, spec in json.loads((root/"vendor/sources.json").read_text(encoding="utf-8")).items():
    data = (root/"vendor"/spec["archive"]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == spec["sha256"], dest
kotlin = src / "java/app/ps5rpk/client"
for file in kotlin.rglob("*.kt"):
    assert "com.metallic.chiaki" not in file.read_text(encoding="utf-8"), file
assert 'name="app_name" translatable="false">PS5RPK<' in (src/"res/values/strings.xml").read_text(encoding="utf-8")
assert 'Java_app_ps5rpk_client_lib_ChiakiNative_' in (src/"cpp/chiaki-jni.h").read_text(encoding="utf-8")
print("Resource XML, app identity, JNI namespace and pinned archives passed")
if args.apk:
    if not args.build_tools:
        parser.error("--apk requires --build-tools pointing at the Android Build Tools directory")
    import os
    bt = args.build_tools.resolve()
    def run(name, *options):
        suffix = (".bat" if name == "apksigner" else ".exe") if os.name == "nt" else ""
        return subprocess.check_output([str(bt / (name + suffix)), *map(str, options)], text=True)
    apk = args.apk.resolve()
    print(run("apksigner", "verify", "--print-certs", apk).splitlines()[1])
    run("zipalign", "-c", "-P", "16", "4", apk)
    info = run("aapt", "dump", "badging", apk)
    print(info.splitlines()[0])
    assert "package: name='app.ps5rpk.client'" in info
    assert "application-label:'PS5RPK'" in info
    assert "launchable-activity: name='app.ps5rpk.client.main.MainActivity'" in info
    manifest = run("aapt","dump","xmltree",apk,"AndroidManifest.xml")
    assert not re.search(r"android:(?:testOnly|debuggable).*0xffffffff",manifest)
    with zipfile.ZipFile(apk) as z:
        assert z.testzip() is None
        native = z.read("lib/arm64-v8a/libchiaki-jni.so")
        dex = b"".join(z.read(n) for n in z.namelist() if n.endswith(".dex"))
        for sym in [b"syncGamepads",b"startPadCheck",b"ULTRA",b"KishiReport;",b"app/ps5rpk/client/lib/ChiakiNative;"]:
            assert sym in dex, sym
        for method in re.findall(r"@JvmStatic\s+external fun (\w+)",(kotlin/"lib/PS5RPK.kt").read_text(encoding="utf-8")):
            assert ("Java_app_ps5rpk_client_lib_ChiakiNative_"+method).encode() in native, method
        assert b"app/ps5rpk/client/lib/" in native
        assert "assets/sgsr1_shader_mobile_edge_direction.frag" in z.namelist()
        print("APK integrity, signing, manifest, controller, renderer and native bridge checks passed")
