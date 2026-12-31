#!/usr/bin/env python3
"""Release checks for an iOS app. Standard library only; reads files, changes nothing.

  release_check.py l10n    [ROOT]            every .strings table and String Catalog has the 12 languages
  release_check.py listing FILE.json         store text: 12 locales, field limits, keyword rules
  release_check.py images  DIR [--devices iphone,ipad,duo,watch]
                                             store images: 12 locales, counts, pixel sizes, no alpha
  release_check.py bundle  PATH.app          the built Release app: ids, keys, languages, manifests

Exit code 1 when a [FAIL] line was printed. [WARN] lines need a human answer.
"""
import argparse
import json
import os
import plistlib
import re
import struct
import sys
from pathlib import Path

APP_LANGUAGES = ["en", "vi", "ja", "ko", "zh-Hans", "zh-Hant", "de", "fr", "es", "it", "pt-BR", "nl"]
STORE_LOCALES = ["en-US", "vi", "ja", "ko", "zh-Hans", "zh-Hant", "de-DE", "fr-FR", "es-ES", "it", "pt-BR", "nl-NL"]
SKIP_DIRS = {".git", "Pods", "DerivedData", "SourcePackages", "node_modules", "build", "Carthage"}

LIMITS = {"name": 30, "subtitle": 30, "keywords": 100, "promo": 170, "description": 4000, "whatsNew": 4000}
REQUIRED_FIELDS = ["name", "subtitle", "keywords", "promo", "description"]
IAP_LIMITS = {"name": 30, "description": 45}
PRICE = re.compile(r"[$€£¥₩₫]\s?\d|\d\s?[$€£¥₩₫]")

IMAGE_SIZES = {
    "iphone": {(1206, 2622), (1179, 2556)},
    "ipad": {(2064, 2752), (2048, 2732)},
    "duo": {(1398, 2034), (2007, 2853)},
    "watch": {(410, 502), (422, 514), (416, 496), (396, 484), (368, 448), (312, 390)},
    "header": {(5244, 2950), (3840, 1646)},
    "search": {(5244, 2950), (3840, 2560), (1920, 1280)},
}
IMAGE_COUNT = {"iphone": (6, 10), "ipad": (3, 10), "duo": (3, 10), "watch": (1, 10), "header": (1, 1), "search": (1, 1)}

GOOGLE_TEST_PUBLISHER = "ca-app-pub-3940256099942544"

failures = 0


def fail(message):
    global failures
    failures += 1
    print(f"[FAIL] {message}")


def warn(message):
    print(f"[WARN] {message}")


def shorten(items, limit=5):
    items = list(items)
    tail = f" … +{len(items) - limit}" if len(items) > limit else ""
    return ", ".join(items[:limit]) + tail


STRINGS_TOKEN = re.compile(
    r'/\*.*?\*/|//[^\n]*|("(?:[^"\\]|\\.)*"|[\w.-]+)\s*=\s*"((?:[^"\\]|\\.)*)"\s*;', re.S)


def read_strings(path):
    raw = path.read_bytes()
    if raw.startswith(b"bplist"):
        return {k: v for k, v in plistlib.loads(raw).items() if isinstance(v, str)}
    text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")
    return {m.group(1).strip('"'): m.group(2) for m in STRINGS_TOKEN.finditer(text) if m.group(1)}


def specifiers(value):
    found = re.findall(r"%(?:(\d+)\$)?[-+0 #]*\d*(?:\.\d+)?(?:hh|h|ll|l|q|z)?([@dDiuUxXofFeEgGcs])", value.replace("%%", ""))
    return sorted((int(position) if position else index, kind) for index, (position, kind) in enumerate(found, 1))


def compare_tables(label, english, table):
    missing = sorted(english.keys() - table.keys())
    extra = sorted(table.keys() - english.keys())
    if missing:
        fail(f"{label}: {len(missing)} keys missing: {shorten(missing)}")
    if extra:
        fail(f"{label}: {len(extra)} keys not in en: {shorten(extra)}")
    for key in sorted(english.keys() & table.keys()):
        if specifiers(english[key]) != specifiers(table[key]):
            fail(f"{label}: format of {key!r} differs from en")
        if english[key].strip() and not table[key].strip():
            fail(f"{label}: {key!r} is empty")


def walk(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not (d.startswith(".") or d.endswith((".app", ".xcarchive")))]
        yield Path(folder), dirs, files


def check_l10n(root):
    tables = 0
    for folder, dirs, files in walk(root):
        languages = {d[:-6] for d in dirs if d.endswith(".lproj") and any((folder / d).glob("*.strings"))}
        if languages:
            for name in sorted({p.name for d in languages for p in (folder / f"{d}.lproj").glob("*.strings")}):
                tables += 1
                present = {l: read_strings(folder / f"{l}.lproj" / name) for l in sorted(languages) if (folder / f"{l}.lproj" / name).exists()}
                where = f"{(folder / name).relative_to(root)}"
                english = present.get("en")
                if english is None:
                    if name != "InfoPlist.strings":
                        fail(f"{where}: no en table")
                    english = {k: v for table in present.values() for k, v in table.items()}
                for language in APP_LANGUAGES[1:]:
                    if language in present:
                        compare_tables(f"{where} [{language}]", english, present[language])
                    else:
                        fail(f"{where}: language {language} missing")
                print(f"[TABLE] {where}: {len(english)} keys, {len(present)} languages")
        for name in files:
            if name.endswith(".xcstrings"):
                tables += 1
                check_catalog(folder / name, root)
    if not tables:
        fail(f"no .strings table or .xcstrings catalog under {root}")


def check_catalog(path, root):
    catalog = json.loads(path.read_text(encoding="utf-8"))
    source = catalog.get("sourceLanguage", "en")
    strings = {k: v for k, v in catalog.get("strings", {}).items() if k.strip() and v.get("shouldTranslate", True)}
    where = path.relative_to(root)
    for language in APP_LANGUAGES:
        if language == source:
            continue
        missing = []
        for key, entry in strings.items():
            localized = entry.get("localizations", {}).get(language)
            unit = (localized or {}).get("stringUnit") or (localized or {}).get("stringSet")
            if localized is None or (unit and unit.get("state") != "translated"):
                missing.append(key)
        if missing:
            fail(f"{where} [{language}]: {len(missing)} strings not translated or waiting for review: {shorten(missing)}")
    print(f"[TABLE] {where}: {len(strings)} strings")


def check_listing(path):
    listing = json.loads(Path(path).read_text(encoding="utf-8"))
    for locale in STORE_LOCALES:
        if locale not in listing:
            fail(f"locale {locale} missing")
    english = listing.get("en-US", {})
    for locale, fields in listing.items():
        if locale not in STORE_LOCALES:
            warn(f"{locale} is not one of the 12 store locales; check the code")
        for field in REQUIRED_FIELDS:
            if not fields.get(field, "").strip():
                fail(f"{locale}: {field} is empty")
        for field, limit in LIMITS.items():
            length = len(fields.get(field, ""))
            if length > limit:
                fail(f"{locale}: {field} is {length} characters, limit {limit}")
        for field in ("name", "subtitle", "keywords", "promo"):
            if PRICE.search(fields.get(field, "")):
                fail(f"{locale}: {field} shows a price (guideline 2.3.7)")
        check_keywords(locale, fields)
        for item in fields.get("iap", []):
            for field, limit in IAP_LIMITS.items():
                value = item.get(field, "")
                if not value or len(value) > limit:
                    fail(f"{locale}: IAP {item.get('id', '?')} {field} is {len(value)} characters, needs 1–{limit}")
        if len({i.get("id") for i in fields.get("iap", [])}) != len({i.get("id") for i in english.get("iap", [])}):
            fail(f"{locale}: IAP list differs from en-US")
        if locale != "en-US" and english.get("description") and fields.get("description") == english["description"]:
            fail(f"{locale}: description is still the English text")
        if len(re.findall(r"https?://", fields.get("description", ""))) < 2:
            warn(f"{locale}: description has no Terms and Privacy links (needed when the app sells a subscription)")
    print(f"[LISTING] {len(listing)} locales")


def check_keywords(locale, fields):
    keywords = fields.get("keywords", "")
    if re.search(r",\s|\s,", keywords):
        fail(f"{locale}: keywords have a space next to a comma")
    terms = [t.strip().lower() for t in keywords.split(",") if t.strip()]
    repeated = sorted({t for t in terms if terms.count(t) > 1})
    if repeated:
        fail(f"{locale}: keywords repeat {shorten(repeated)}")
    title = set(re.findall(r"\w+", f"{fields.get('name', '')} {fields.get('subtitle', '')}".lower()))
    wasted = sorted(set(terms) & title)
    if wasted:
        fail(f"{locale}: keywords already in name or subtitle: {shorten(wasted)}")


def image_info(path):
    data = path.read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        width, height = struct.unpack(">II", data[16:24])
        header = data[:data.find(b"IDAT")]
        return width, height, data[25] in (4, 6) or b"tRNS" in header
    if data[:2] == b"\xff\xd8":
        offset = 2
        while offset + 9 < len(data):
            if data[offset] != 0xFF:
                break
            marker = data[offset + 1]
            if marker == 0xFF:
                offset += 1
                continue
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", data[offset + 5:offset + 9])
                return width, height, False
            offset += 2 + struct.unpack(">H", data[offset + 2:offset + 4])[0]
    return None


def check_images(root, devices):
    kinds = devices + ["header", "search"]
    for locale in STORE_LOCALES:
        folder = root / locale
        if not folder.is_dir():
            fail(f"{locale}: folder missing")
            continue
        files = [p for p in sorted(folder.iterdir()) if p.suffix.lower() in (".png", ".jpg", ".jpeg")]
        for kind in kinds:
            matching = [p for p in files if re.fullmatch(rf"{kind}(-.+)?", p.stem)]
            low, high = IMAGE_COUNT[kind]
            if not low <= len(matching) <= high:
                fail(f"{locale}: {len(matching)} {kind} images, needs {low}–{high}")
            for path in matching:
                info = image_info(path)
                if info is None:
                    fail(f"{locale}/{path.name}: not a readable PNG or JPEG")
                    continue
                width, height, alpha = info
                sizes = IMAGE_SIZES[kind]
                turned = kind not in ("header", "search", "watch") and (height, width) in sizes
                if (width, height) not in sizes and not turned:
                    fail(f"{locale}/{path.name}: {width}×{height} is not a {kind} size")
                if alpha:
                    fail(f"{locale}/{path.name}: has an alpha channel")
        print(f"[IMAGES] {locale}: {len(files)} files")


def text_values(node):
    if isinstance(node, dict):
        for value in node.values():
            yield from text_values(value)
    elif isinstance(node, list):
        for value in node:
            yield from text_values(value)
    elif isinstance(node, str):
        yield node


def check_bundle(app):
    if not (app / "Info.plist").exists():
        fail(f"{app}: no Info.plist; build the Release configuration first")
        return
    info = plistlib.loads((app / "Info.plist").read_bytes())
    values = list(text_values(info))
    if any("$(" in v for v in values):
        fail("Info.plist still has an unresolved $(…) variable")

    for bundle in [app, *sorted(app.glob("PlugIns/*.appex")), *sorted(app.glob("Watch/*.app"))]:
        languages = {p.name[:-6] for p in bundle.glob("*.lproj")}
        missing = [l for l in APP_LANGUAGES if l not in languages]
        if missing and bundle == app:
            fail(f"{bundle.name}: languages missing: {', '.join(missing)}")
        elif missing:
            warn(f"{bundle.name}: no .lproj for {', '.join(missing)}; fine only when its text comes from tables in code")
        if not (bundle / "PrivacyInfo.xcprivacy").exists():
            (fail if bundle == app else warn)(f"{bundle.name}: no PrivacyInfo.xcprivacy")
        inner = plistlib.loads((bundle / "Info.plist").read_bytes())
        for key in ("CFBundleShortVersionString", "CFBundleVersion"):
            if inner.get(key) != info.get(key):
                warn(f"{bundle.name}: {key} {inner.get(key)} differs from the app's {info.get(key)}")

    if "ITSAppUsesNonExemptEncryption" not in info:
        warn("ITSAppUsesNonExemptEncryption is not set; App Store Connect will ask on every upload")
    for path in sorted(app.rglob("*.storekit")):
        fail(f"{path.relative_to(app)}: StoreKit test file is in the app")

    for language in APP_LANGUAGES:
        table = app / f"{language}.lproj" / "InfoPlist.strings"
        purposes = {k for k in info if k.endswith("UsageDescription")}
        translated = read_strings(table).keys() if table.exists() else set()
        if language != "en" and purposes - translated:
            fail(f"{language}: permission texts not translated: {shorten(sorted(purposes - translated))}")

    key = info.get("RevenueCatAPIKey")
    if key is not None and not key.startswith("appl_"):
        fail("RevenueCatAPIKey is not an App Store key (appl_…)")

    manifest_path = app / "PrivacyInfo.xcprivacy"
    manifest = plistlib.loads(manifest_path.read_bytes()) if manifest_path.exists() else {}
    collected = {d.get("NSPrivacyCollectedDataType") for d in manifest.get("NSPrivacyCollectedDataTypes", [])}
    has_revenuecat = key is not None or any(app.rglob("RevenueCat*.bundle"))
    if has_revenuecat and "NSPrivacyCollectedDataTypePurchaseHistory" not in collected:
        warn("RevenueCat is in the app but the manifest does not declare PurchaseHistory")
    if "GADApplicationIdentifier" in info:
        check_ads(app, info, values, manifest, collected)
    print(f"[BUNDLE] {app.name} {info.get('CFBundleShortVersionString')} ({info.get('CFBundleVersion')})")


def check_ads(app, info, values, manifest, collected):
    if any(GOOGLE_TEST_PUBLISHER in v for v in values):
        fail("Info.plist has Google's test ad ids")
    for path in sorted(app.rglob("ads.json")):
        config = json.loads(path.read_text(encoding="utf-8"))
        if any(GOOGLE_TEST_PUBLISHER in v for v in text_values(config)):
            fail(f"{path.relative_to(app)}: Google's test ad ids")
        if config.get("environment") != "production":
            fail(f"{path.relative_to(app)}: environment is not production")
        if config.get("appId", info["GADApplicationIdentifier"]) != info["GADApplicationIdentifier"]:
            fail(f"{path.relative_to(app)}: appId differs from GADApplicationIdentifier")
    if "NSUserTrackingUsageDescription" not in info:
        fail("ads without NSUserTrackingUsageDescription")
    networks = len(info.get("SKAdNetworkItems", []))
    if networks < 2:
        warn(f"SKAdNetworkItems has {networks} entry; copy Google's current full list")
    if "NSPrivacyCollectedDataTypeDeviceID" not in collected:
        warn("ads in the app but the manifest does not declare DeviceID")
    if not manifest.get("NSPrivacyTracking"):
        warn("ads in the app and NSPrivacyTracking is false; decide it from Xcode's privacy report")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("l10n").add_argument("root", nargs="?", default=".", type=Path)
    commands.add_parser("listing").add_argument("file", type=Path)
    images = commands.add_parser("images")
    images.add_argument("dir", type=Path)
    images.add_argument("--devices", default="iphone")
    commands.add_parser("bundle").add_argument("app", type=Path)
    args = parser.parse_args()

    if args.command == "l10n":
        check_l10n(args.root)
    elif args.command == "listing":
        check_listing(args.file)
    elif args.command == "images":
        devices = [d for d in args.devices.split(",") if d]
        unknown = [d for d in devices if d not in ("iphone", "ipad", "duo", "watch")]
        if unknown:
            parser.error(f"unknown device {', '.join(unknown)}")
        check_images(args.dir, devices)
    else:
        check_bundle(args.app)
    print(f"[STATUS] {'FAILED' if failures else 'OK'} · {failures} problem(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
