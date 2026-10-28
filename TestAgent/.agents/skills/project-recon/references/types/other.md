# Other types: Games · Desktop · Embedded · Smart contracts · CMS · Legacy

## Games

| Engine | Signals | Layers/entry points |
|---|---|---|
| Unity | `Assets/`, `ProjectSettings/ProjectVersion.txt`, `Packages/manifest.json` | Scenes (`*.unity`) are the entry; `MonoBehaviour` attached to GameObjects; ScriptableObjects for data; `Assets/Scripts/` organized by system (Player, UI, Audio, Save) |
| Godot | `project.godot`, `*.tscn`, `*.gd` | Main scene in `project.godot`; autoloads (singletons) are the wiring |
| Unreal | `*.uproject`, `Source/`, `Content/` | `GameMode`, `PlayerController`, Blueprints (binary — read via the editor) |

Recon: list scenes + the startup scene → main systems (input, gameplay loop, UI, save/load, networking, audio) → where game data/config lives (ScriptableObjects, JSON, CSV) → the `Update`/tick loop. Risks: logic hidden in Blueprints/scenes (not greppable), singletons/autoloads everywhere, allocations inside `Update`, large assets without LFS, engine version must match exactly.

## Desktop (Electron · Tauri · native)

- Electron: `main` process (`main.js`, `electron/`) vs. `renderer` (web frontend — see `web-frontend.md`) vs. `preload` (the bridge, `contextBridge`). **The IPC layer is the key boundary** — list `ipcMain.handle`/`ipcRenderer.invoke` channels. Risks: `nodeIntegration: true`, `contextIsolation: false`, unsigned auto-updates.
- Tauri: `src-tauri/` (Rust, `#[tauri::command]`) + frontend; read `tauri.conf.json` (allowlist/capabilities).
- Native: WPF/WinForms (`*.xaml`, `*.csproj`), macOS AppKit, Qt (`*.pro`, `CMakeLists.txt`, `*.ui`) — apply the UI → State → Domain → Data model like mobile.

## Embedded / Firmware

Signals: `platformio.ini`, `*.ino`, `CMakeLists.txt` + `*.ld` (linker scripts), `sdkconfig` (ESP-IDF), `Makefile` + vendor HAL (STM32Cube), Zephyr (`prj.conf`, `west.yml`).
Layers: Board/BSP & HAL → drivers → middleware (RTOS tasks, network stack, filesystem) → application (state machines) → protocols (MQTT, BLE GATT, Modbus).
Read: `main()`/`app_main()`, RTOS config (tasks, priorities, stack sizes), interrupt tables (ISRs), pinout, memory map. Risks: races between ISRs and tasks, dynamic allocation, watchdogs, toolchain/SDK version dependencies, OTA without rollback. **Never flash devices** during recon.

## Smart contracts / Web3

Signals: `hardhat.config.*`, `foundry.toml`, `contracts/*.sol`, `Anchor.toml` (Solana), `Move.toml`.
Layers: contracts (state + external/public functions) → libraries/inheritance (OpenZeppelin) → deploy/migration scripts → deployed addresses per network (`deployments/`) → frontend/SDK calling the contracts.
Read: state-changing `external`/`public` functions, access-control modifiers (`onlyOwner`, roles), upgrade mechanisms (proxies), money flows (transfers, approvals). Risks: reentrancy, wrong permissions, oracles, upgrade-proxy storage collisions, deploy keys in the repo. Run `forge test`/`npx hardhat test` on a local network; **do not** run deploy scripts.

## CMS / WordPress / Traditional PHP

WordPress: `wp-config.php`, `wp-content/themes|plugins`. Features live in the theme (`functions.php`, template hierarchy) and custom plugins; hooks (`add_action`, `add_filter`) are the wiring mechanism — grep them to map the flow. Headless CMS (Strapi, Sanity, Contentful): read content types/schemas first. Risks: outdated third-party plugins, direct edits to core/plugins, hand-written SQL, unchecked uploads.

## Undocumented legacy (any language)

When there is no README, no tests, and no one who understands it:
1. **Get it running** before anything else (L2) — containerize if needed, only inside the working directory.
2. **Start from the boundaries:** the UI users see, endpoints, DB tables, input/output files, cron jobs. Grep display strings/table names to find the handling code.
3. **Git forensics** (`git-forensics.md`) in place of documentation: commit messages, who changed what.
4. **Characterization tests** (Michael Feathers): before changing anything, write tests recording the *current* behavior (correct or not) of the area you're about to touch — propose this in the Plan, don't do it during recon unless asked.
5. **Seams:** record insertion points for replacing/testing the area about to change (parameters, interfaces, config).
6. Mark ❓ freely and give the user a list of questions — with legacy code, the right questions are worth more than guesses.
