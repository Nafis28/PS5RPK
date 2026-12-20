# Contributing

Start with [the build guide](docs/BUILD.md). Use a topic branch and keep each change focused. For input issues, include the controller model, Android version, timing of attachment and a short sequence that reproduces the problem. For video issues, include the stream profile and whether upscaling was active.

Run `python tools/check.py` and build the development APK. Include results from the relevant [verification steps](docs/BUILD.md#verification). Identify any device tests you could not run. For visual changes include screenshots of the relevant screen in portrait and landscape with device names and account data removed.

Avoid committing expanded dependencies, local SDK paths, logs, pairing exports, credentials, APKs and keystores. See [security reporting](SECURITY.md) for sensitive issues. Changes should retain upstream attribution and be distributable under the project's licence.
