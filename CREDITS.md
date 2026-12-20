# Credits and source history

PS5RPK is a personal Android fork maintained by Nafis Haider. The project builds on substantial work by the following authors and communities.

| Project | Contribution |
| --- | --- |
| [Momiji](https://github.com/yazanj082/momiji) by Yazan Jarrar | Direct Android base, including discovery, registration, playback, settings, controller support and rendering. Based on [v1.1.5 at commit 126bb0d](https://github.com/yazanj082/momiji/tree/126bb0da0851a6260237cc8fc0b39ebb40a66a62). |
| [Chiaki](https://github.com/thestr4ng3r/chiaki) by Florian Märkl | Original open-source Remote Play engine. See the [Chiaki source repository](https://git.sr.ht/~thestr4ng3r/chiaki). |
| [chiaki-ng](https://github.com/streetpea/chiaki-ng) by Street Pea and contributors | Further development of the streaming engine inherited through Momiji. |
| [chiaki-ng-android-extended](https://github.com/SalamiTheMan/chiaki-ng-android-extended) by SalamiTheMan | Android work in the upstream lineage. |
| [Snapdragon Game Super Resolution](https://github.com/SnapdragonGameStudios/snapdragon-gsr) by Qualcomm | [Adapted shader](android/app/src/main/assets/sgsr1_shader_mobile_edge_direction.frag) under [BSD 3-Clause](LICENSES/BSD-3-Clause.txt). |

## Changes in this fork

The Kishi releases add per-device setup, test reporting, controller recovery, touchpad click access, an Ultra profile and adjustable sharpening. The PS5RPK release introduces its own namespace, launcher, forest artwork, Material palette, source packaging, checks and documentation. See [CHANGELOG.md](CHANGELOG.md) for the modification history. The gamepad and tree illustrations were generated with AI using a supplied forest illustration as visual direction.

The project retains [COPYING](COPYING) and the [AGPL v3 terms with the OpenSSL permission](LICENSES/AGPL-3.0-only-OpenSSL.txt). Third-party code remains under its respective notices. [Native dependency archives](vendor/sources.json) include their source and upstream notices. Run `python tools/prepare.py` to inspect the expanded sources. Android dependencies are declared in [Gradle](android/app/build.gradle).

PlayStation and PS5 are marks of Sony Interactive Entertainment. Razer and Kishi belong to their respective owners. Product names identify compatible hardware. No affiliation or endorsement is implied.
