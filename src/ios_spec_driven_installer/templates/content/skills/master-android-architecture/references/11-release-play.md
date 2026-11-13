# 11 — CI/CD, Release, Google Play

## Table of contents
1. CI pipeline
2. CD & app signing
3. Versioning
4. Release flow
5. Feature flags & kill switch
6. Forced updates
7. New developer accounts
8. Play compliance
9. Rejected/removed app — handling
10. Post-release operations

---

## 1. CI pipeline (GitHub Actions/GitLab/Bitrise)
On every PR:
1. Checkout, JDK 17, Gradle cache (setup-gradle).
2. `spotlessCheck detekt lint`.
3. `testDevDebugUnitTest` + screenshot verification.
4. `assembleDevDebug`.
5. (Optional) APK size check, module graph.

Main branch: add a release build and push to internal testing.
Nightly: device tests (Gradle Managed Devices), Macrobenchmark, Baseline Profile generation.

## 2. CD & app signing
- **Play App Signing**: Google holds the app signing key; the team holds the upload key.
- Store the upload key and its password in CI secrets (base64 keystore), not in the repo. Back them up securely; if the upload key is lost, there is a reset process via the Play Console.
- Automatic upload: Gradle Play Publisher or Fastlane `supply`, to the internal track.
- Upload the R8 mapping file to decode stack traces (Play + Crashlytics).

## 3. Versioning
- `versionCode`: increments automatically (CI build number or computed from versionName), and always goes up.
- `versionName`: SemVer `MAJOR.MINOR.PATCH`.
- Git tag every release; generate the changelog from Conventional Commits.

## 4. Release flow
Internal (team, daily) → Closed testing (QA, close users) → Open testing (optional) → Production **staged rollout**: 1% → 5% → 20% → 50% → 100%, each step lasting 24-48 hours.
- Stop criteria: crash-free users decrease, ANRs increase versus the previous build, new severe bugs, or bad reviews increase.
- Fixed release train (e.g., 2 weeks): cut the release branch on a fixed day; unfinished features stay behind flags rather than holding up the whole train.
- Hotfix: fix on the main branch, cherry-pick into the release branch, new versionCode.
- You cannot roll back on Play: a "rollback" means releasing a new build with a higher versionCode that contains the old code, or disabling the feature with a flag.

## 5. Feature flags & kill switch
- Remote Config or a flag service; safe default values for when there is no network.
- Every major feature has a flag; clean up old flags after the feature is stable at 100% (leaving them too long becomes technical debt).
- Kill switch for risky integrations (payments, new SDKs).

## 6. Forced updates
- In-app updates API (immediate for critical fixes, flexible for regular releases).
- The backend returns `minSupportedVersion`; apps below this version show an update-required screen — necessary when an API change is not backward compatible.

## 7. New developer accounts
Recently created personal accounts must run closed testing with a minimum number of testers for a minimum number of days before they can go to production. These numbers may change — check the current Play Console Help and include them in the project plan (this usually adds ~2-3 weeks).

## 8. Compliance checklist
See `assets/checklists/release-checklist.md` (use before every major release and re-check annually).

## 9. Rejected/removed — handling
1. Read the violation email carefully: which policy, and what evidence.
2. Cross-check: Data safety vs. the actual SDKs; sensitive permissions vs. features; metadata (description, images) vs. the app.
3. Fix the root cause, release a new build, and only then appeal if you believe the decision was wrong — the appeal should state specifics.
4. Write a postmortem and add it to the checklist.

## 10. Post-release operations
- Dashboard: crash-free users (target > 99.5%), ANR rate, cold start, reviews, uninstall rate, business metrics.
- Automatic alerts when crashes spike.
- Bug triage: P0 (crash in a main flow, data loss, payments) → hotfix; P1 → next release; P2 → backlog.
- Reply to reviews on Play.
- Postmortems do not blame individuals for major incidents: timeline, root cause, why it was not detected early, and preventive actions with owners.
