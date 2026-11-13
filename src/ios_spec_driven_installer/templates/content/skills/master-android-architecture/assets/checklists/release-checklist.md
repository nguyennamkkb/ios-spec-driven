# Release & Google Play Compliance Checklist

Check before every major release; do a full review annually (June–July).

## Technical
- [ ] targetSdk meets the current requirement (from 31/8/2026: API 36) — recheck the new deadline.
- [ ] Play Billing Library ≥ 8 if the app sells in-app purchases.
- [ ] Release build: R8 enabled, mapping file uploaded, logging off.
- [ ] Baseline Profile regenerated if the main flows changed.
- [ ] versionCode incremented, versionName correct, git tag.
- [ ] AAB signed with the upload key (Play App Signing).
- [ ] Tested on: oldest supported Android, latest Android, low-end device, large screen/foldable.
- [ ] DB migration from the previous version tested with real data.
- [ ] Feature flags default correctly; kill switch ready for risky features.

## Policy
- [ ] Data safety form matches the app's data and every SDK that collects data.
- [ ] Privacy policy URL works.
- [ ] Account deletion available in the app and via web (if the app has accounts).
- [ ] Sensitive permissions have a valid reason and are declared in Play Console.
- [ ] Foreground service types declared correctly and justified.
- [ ] Content rating, target audience (special rules if children are targeted).
- [ ] Metadata (description, images, video) matches the real app.
- [ ] New developer account: closed testing requirement completed.

## Rollout
- [ ] Release notes.
- [ ] Staged rollout 1% → 5% → 20% → 50% → 100%; a named person monitors it.
- [ ] Halt thresholds: crash-free users, ANR rate compared with the previous release.
- [ ] Hotfix plan (branch, owner).

## Post-release
- [ ] Monitor vitals for 48 hours after each step.
- [ ] Reply to reviews; log new bugs in the backlog with priority.
