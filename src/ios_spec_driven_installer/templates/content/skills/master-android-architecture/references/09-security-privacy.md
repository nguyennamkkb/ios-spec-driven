# 09 — Security & Privacy

## Table of contents
1. Foundational mindset
2. Data storage
3. Networking
4. Authentication
5. Permissions
6. App integrity
7. Code & build
8. Privacy & compliance
9. Checklist by app sensitivity level

---

## 1. Foundational mindset
- **Everything in the APK can be read.** There are no real secrets on the client; trusted logic (prices, permissions, promotions) must be verified on the server.
- Simple threat model: who attacks (cheating users, device thieves, network eavesdroppers), what they want, and the cost if they succeed. Invest in protection proportionally.

## 2. Storage
| Data | Store in |
|---|---|
| Tokens, session keys | DataStore encrypted with an AES key in Android Keystore |
| Ordinary user data | Room in the app's internal storage |
| Highly sensitive data (medical, financial) | Room + encryption (SQLCipher) or field-level encryption |
| Non-sensitive settings | Regular DataStore |
| Temporary files | `cacheDir` |

- Jetpack Security Crypto (EncryptedSharedPreferences) is deprecated → use Keystore directly (Tink or a self-written helper) with DataStore.
- Exclude sensitive data from backups: `dataExtractionRules` / `fullBackupContent`.
- Do not write sensitive data to shared external storage.
- Sensitive screens: `FLAG_SECURE` to block screenshots and previews in recent apps.

## 3. Networking
- HTTPS is mandatory; `network_security_config.xml` with `cleartextTrafficPermitted="false"`.
- Certificate pinning for financial/medical apps: pin public keys, keep backup pins, and have a rotation plan (an expired pin = a dead app).
- Do not disable certificate validation, not even in debug for staging — use `debug-overrides` in the network security config.
- Do not ship high-privilege API keys in the app; if a key is unavoidable (Maps), restrict it by package + SHA-1 in the provider's console.

## 4. Authentication
- Credential Manager: passkeys, saved passwords, and Sign in with Google in one API.
- OAuth/OIDC: Authorization Code + PKCE via Custom Tabs (AppAuth), not a WebView.
- Biometrics: `BiometricPrompt` + Keystore keys that require user authentication (`setUserAuthenticationRequired`) for sensitive operations.
- Sessions: short-lived access tokens, rotating refresh tokens, revoked on sign-out.

## 5. Permissions
- Request permissions at the moment the user needs the feature, with an explanation; handle denial and "don't ask again".
- Prefer APIs that need no permission: Photo Picker (instead of reading all photos), the system Contacts picker (Android 17), Storage Access Framework, approximate location.
- Foreground services: declare the correct `foregroundServiceType` and the matching permission.
- Exact alarms, background location, SMS/Call log, all-files access: only when the core feature requires them, and be prepared to justify them to Play.
- Exported components: set `android:exported` explicitly; internal intents use explicit intents; PendingIntents use `FLAG_IMMUTABLE`.

## 6. App integrity
- Play Integrity API: verifies a genuine app, a trusted device, and installation from Play — **check the token on the server**, not on the client.
- Firebase App Check if you use a Firebase backend.
- Root/hook detection only makes attacks harder; it cannot stop a determined attacker — use it for financial apps combined with server-side checks.

## 7. Code & build
- R8 obfuscates class names (not real security, but it raises the cost of reverse engineering).
- Turn off logging in release (`Timber` plants DebugTree only in debug; R8 `-assumenosideeffects` for `Log`).
- Do not commit production keystores, `google-services.json` if the repo is public, or `.env` files.
- Scan dependencies for known vulnerabilities (Dependabot/OWASP); update regularly.
- Android 17: dynamically loaded native libraries must be read-only; avoid loading code from external sources.
- WebView: disable JavaScript if not needed, do not use `addJavascriptInterface` with untrusted content, and validate URLs in `shouldOverrideUrlLoading`.
- Deep links: validate parameters; use App Links (`autoVerify`) for your own domain.

## 8. Privacy & compliance
- The Data safety form on Play must match the data the app **and every SDK** actually collects.
- A public privacy policy.
- Account deletion available in the app and via the web.
- Collect the minimum; analytics must not send PII; let users disable personalization if needed.
- Comply with local laws (e.g., Vietnam's personal data protection regulations, GDPR when there are EU users) — advise users to seek legal counsel for specific cases.

## 9. Checklist by level
**All apps**: HTTPS, no secrets in code, encrypted tokens, logging off in release, minimal permissions, correct Data safety form.
**Has accounts/payments**: + Credential Manager, rotating refresh tokens, Play Integrity for critical operations, server-side purchase verification.
**Financial/medical**: + pinning, FLAG_SECURE, database encryption, biometrics for transactions, periodic penetration testing, abnormal-environment detection.
