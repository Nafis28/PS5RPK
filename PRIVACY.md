# Privacy in PS5RPK 0.3.0

PS5RPK has no project-operated account service, analytics SDK or advertising backend. Using it still involves your console, your network and, for some features, external services.

- **On the device** — Registered console names, addresses, pairing keys, preferences and recent session logs are stored locally. Android backup is disabled for the app. The optional Android TV channel may show console names on the home screen.
- **Local streaming** — The device searches the local network for consoles. Video, sound and controller input travel between the Android device and the console.
- **Registration** — Supply the Base64 Account ID yourself or use Sony sign-in. The app uses the sign-in response to retrieve the ID. Sony's page normally opens in a browser, with an embedded fallback on some devices. Check the destination before signing in. Protect the redirect URL as a credential.
- **Away from home** — Enabling this feature stores sign-in tokens and account identifiers on the device separately from exported settings. It contacts PlayStation Network for console lookup and session setup. Sign out to remove this stored login. Network traversal may download a STUN server list from GitHub, contact external STUN servers that see your public IP, and request a router port mapping using UPnP.
- **Export and diagnostics** — Exported JSON contains console keys. Keep it private and delete the transfer copy. Controller test reports include API level, device names, hardware identifiers, axis ranges and recent button events. Copying a report places it on the system clipboard. Inspect reports and logs before sharing.
- **External links** — Sony and GitHub apply their own policies when you visit their services.

Clear app data or uninstall to remove local app storage. Delete exported copies separately. For a security concern see [SECURITY.md](SECURITY.md).
