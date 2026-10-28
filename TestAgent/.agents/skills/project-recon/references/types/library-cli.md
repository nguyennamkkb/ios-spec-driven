# Libraries · SDKs · CLI tools · Plugins

The core difference: your users are **other developers**. "Features" = the **public surface** (public API, CLI commands, hooks/extension points), and every change must account for **backward compatibility**.

## Quick identification

| Signal | Hint |
|---|---|
| `package.json` with `main`/`module`/`exports`/`types`, no app entry | JS/TS library |
| `package.json#bin`, `[project.scripts]` (pyproject), `console_scripts`, `cmd/` Go, `[[bin]]` Cargo, `clap`/`cobra`/`click`/`typer`/`commander`/`yargs` | CLI |
| `Package.swift` with only `.library`, `*.podspec` | Swift library |
| `build.gradle` with `maven-publish`, `com.android.library` | Android/JVM library |
| `src/lib.rs`, `[lib]` | Rust crate |
| `plugin.json`, `manifest.json` (VS Code `contributes`, browser extensions), `*.gemspec`, `setup.py` | Plugin / extension / package |
| `examples/`, `docs/`, `CHANGELOG.md`, `.changeset/` | Standard release process |

## Typical layer model

| Layer | Contents |
|---|---|
| Public surface | `index.ts`/`exports`, `__init__.py` + `__all__`, `pub` items, public headers, CLI commands & flags, extension points |
| Core | algorithms, engines, parsers — where most logic lives |
| Adapters | platform/framework integrations (`adapters/`, `platforms/`, `integrations/`) |
| I/O & environment | file system, networking, processes, config (`~/.toolrc`), env |
| Support | errors, logging, utils, internals (`internal/`, `_private`) |
| Distribution | builds (tsup, rollup, setuptools, goreleaser), versioning, release CI, docs site |

## What to read first

1. **Public API:** `exports`/`index`/`__init__` files; generated `.d.ts`; `pub use` in `lib.rs`. CLI: run `--help` for the root command and each subcommand (safe) → the L4 feature list.
2. `examples/` and README usage — how users actually call it.
3. `CHANGELOG.md` + git tags: semver policy, recent breaking changes, supported versions.
4. Tests: tests are often the best documentation of expected behavior; are there tests for the public API? Snapshot/golden files?
5. Compatibility matrix: supported runtime versions (`engines`, `python_requires`, MSRV, CI matrix), peer dependencies.
6. Build & release: build commands, outputs (ESM/CJS, wheel, binary), who publishes and when.

## Useful commands

```bash
node -e "console.log(Object.keys(require('./package.json').exports||{}))"
grep -nE '"(main|module|types|exports|bin|peerDependencies|engines)"' package.json
<tool> --help ; <tool> <sub> --help                       # list CLI commands
grep -rn "^pub fn\|^pub struct\|^pub enum\|^pub trait" src | wc -l      # Rust: surface size
grep -n "__all__" -r src/ ; python -c "import pkg; print(dir(pkg))"
git tag --sort=-v:refname | head ; head -60 CHANGELOG.md
```

## Sample flow trace

Library: public call `parse(input, opts)` → option validation → core (tokenize → build AST) → platform adapter → return results / throw what error type. CLI: `tool build --watch` → parse argv → load config (file → env → flags, in what precedence?) → command handler → core → output (stdout/stderr, exit code).

## Characteristic risks

- Accidentally **breaking** the public API (renames, changed return types, changed defaults, changed CLI exit codes/output formats that user scripts depend on).
- Things marked "internal" still being exported and already used by consumers.
- Heavy dependencies or side effects on import; broken tree-shaking.
- Multiple runtimes/platforms supported (Node vs. browser, Windows paths, Python 3.9–3.13) — incomplete test matrix.
- Errors/exceptions without clear types → users can't catch them.
- No changelog/semver → can't tell which version users are pinned to.
