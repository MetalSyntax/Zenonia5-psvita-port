<h1 align="center">
  <img src="extras/livearea/bg0.png" alt="Zenonia 5 PS Vita Banner" width="700"><br>
  Zenonia 5: Wheel of Destiny · PS Vita Port
</h1>

<p align="center">
  <b>Native port of Zenonia 5: Wheel of Destiny (Gamevil) for PlayStation Vita and PlayStation TV.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-PS%20Vita%20%7C%20PS%20TV-003791.svg?style=flat-square&logo=playstation" alt="Platform" />
  <img src="https://img.shields.io/badge/Origin-iOS-000000.svg?style=flat-square&logo=apple" alt="Origin" />
  <img src="https://img.shields.io/badge/Title%20ID-PSVZ5I001-ff69b4.svg?style=flat-square" alt="Title ID" />
  <img src="https://img.shields.io/badge/Engine-cocos2d--x-brightgreen.svg?style=flat-square" alt="Engine" />
  <img src="https://img.shields.io/badge/Renderer-vitaGL%20%28GLES%201.1%29-orange.svg?style=flat-square" alt="Renderer" />
  <img src="https://img.shields.io/badge/Status-Playable%20%28beta%29%20%28v0.3%29-yellowgreen.svg?style=flat-square" alt="Status" />
</p>

<p align="center">
  <a href="#-description">Description</a> •
  <a href="#-features">Features</a> •
  <a href="#-controls">Controls</a> •
  <a href="#-installation">Installation</a> •
  <a href="#-known-issues">Known Issues</a> •
  <a href="#-building-from-source">Build</a> •
  <a href="#-credits">Credits</a>
</p>

---

## 📖 Description

An unofficial, native **iOS-to-PS Vita wrapper port** of *Zenonia 5: Wheel of Destiny* (originally developed by **Gamevil**). There is no ELF of the game here: this port ships its own **Mach-O loader** that maps the official ARMv7 executable (`Zenonia5`, armv7 slice of the 1.1.3 IPA) into PS Vita RAM and replaces the Apple frameworks it uses (Foundation, UIKit, CoreGraphics/CoreText, AudioToolbox, AVFoundation, OpenAL, SystemConfiguration, StoreKit) with native implementations on top of **vitaGL**, **FreeType**, **libvorbis** and the Vita system libraries. The game's online server no longer exists, so the login it needs is answered by a small **server emulator** built into the loader.

---

## 🎮 Status & Playability

**Status: Playable (beta) (v0.3)** — on physical PlayStation Vita hardware the game boots, reaches the title
screen and the main menu without online popups, and is playable in-game.

- [x] **Mach-O loader**: maps the image `0x4000–0x24C000` at `0x98004000` (`MACHO_SLIDE`), applies 33,785 rebase words, resolves 2,889 import slots (46 left as logging stubs), registers the game's 116 Objective-C classes and runs its 217 static initializers. *Verified on console.*
- [x] **Graphics**: cocos2d-x (GLES1) on vitaGL. The game is told it runs on an iPhone 5 (`UIScreenMode` 640×1136, landscape views 568×320), so it uses its 16:9 layout, scaled to the full 960×544 screen. *Verified on console.*
- [x] **Text & Fonts**: CoreText/CoreGraphics/FontLabel text is rendered with FreeType from one bundled `font.ttf`: NanumGothic (Latin + Korean) merged with the accented Latin glyphs of DejaVu Sans (`tools/merge_latin_font.py`), so Spanish text shows á é í ó ú ñ. *Verified on console.*
- [x] **Online**: Gamevil Live and the in-app purchase notice are disabled (Objective-C method overrides, port of the iPhone tweak in `tools/iphone/z5nolive.m`); the login to the game server is answered locally with a default player ID (`jugador01`). *Verified on console.*
- [x] **Touch & Controls**: front touch screen plus physical buttons mapped to the on-screen joystick, attack and skills through `controls.txt`. *Verified on console.*
- [x] **Audio**: music (`AVAudioPlayer`) and sound effects (OpenAL/CocosDenshion) play through `sceAudioOut` from `.ogg` files converted from the IPA. *Verified on console.*
- [x] **Saves**: progress is written to `ux0:data/zenonia5ios/Documents/zndata.dat`.
- [x] **Hidden touch HUD**: the on-screen joystick, attack and skill buttons are hidden (still active to touch); **L + R** shows or hides them.
- [x] **Options menu (`START + SELECT`, `menu-extras-vita`, v0.3)**: unified 4-tab overlay (Controls, Graphics, Performance, System) with front touch and stick/D-Pad navigation—remap buttons, toggle the touch HUD, switch aspect ratio, scaling filter, screen rotation, MSAA, CRT/LCD/Sharpen shaders, FPS counter, FPS limit, and power profile.
- [x] **LiveArea & 3-language manual (v0.3)**: `ad0` LiveArea layout (without `pic0.png`) and lightweight 3-language PS Vita manual (`en`/`es`/`pt` in `extras/manual/`).
- [ ] **FPS counter & FPS limit**: rows in the Performance tab — on-screen FPS counter and optional 30/60 FPS limit. *Not yet tested on console.*
- [ ] **Performance**: CPU at 444 MHz. The game caps itself at 30 FPS; menus run at 27–30 FPS, busy fights drop to about 21–24 FPS, and going from the title to the menu still takes several seconds (see Known Issues).

### 📋 Changelog

#### v0.3

- **Unified `menu-extras-vita` (`START + SELECT`)**: 4-tab overlay (Controls, Graphics, Performance, System) with front touch and stick/D-Pad navigation, button remapping, touch HUD toggle, aspect ratio, scaling filter, screen rotation, MSAA, post-process shaders (`OFF / CRT / LCD / Sharpen`), FPS limit & counter, power profile, and crash guard / GitHub update check.
- **`ad0` LiveArea & 3-language Vita manual**: updated to an `ad0` LiveArea layout (without `pic0.png`) and bundled a lightweight 3-language manual (`en`/`es`/`pt`) in `extras/manual/`.

#### v0.1

First public build of the native iOS → PS Vita port. On the console the game boots to the title screen, logs in
to an emulated server with a default player ID, reaches the main menu and is playable in-game. Release notes:
[`RELEASE.md`](RELEASE.md).

---

## ✨ Features

| Feature | Status | Notes |
| :--- | :---: | :--- |
| Boots to gameplay | ✅ | Title screen, main menu and in-game play verified on hardware |
| Graphics / renderer | ✅ | cocos2d-x (GLES1) on vitaGL; 16:9 layout scaled to 960×544 |
| Audio & music | ✅ | Music and sound effects from `.ogg` files converted from the IPA |
| Video / cutscenes | ➖ | Not documented in this port |
| Physical buttons | ✅ | Attack, skills, pause and skip through `controls.txt` |
| Analog sticks / camera | ✅ | Left stick drags the on-screen joystick to move |
| Touch screen | ✅ | Front touch screen drives the game controls |
| Button remapping / port menu | 🧪 | Unified `menu-extras-vita` (`START + SELECT` 4-tab menu: Controls, Graphics, Performance, System); FPS/shader rows pending console verification |
| Save data | 🧪 | `ux0:data/zenonia5ios/Documents/zndata.dat`; written by the game, not separately confirmed on console |
| Native trophies | ➖ | Not implemented |
| Languages | 🧪 | Spanish accents via the merged `font.ttf`; language switching not documented |
| Performance | 🟡 | Capped at 30 FPS; menus 27–30 FPS, busy fights about 21–24 FPS |
| Online / IAP / ads | ➖ | Gamevil Live disabled; login answered by the built-in server emulator; in-app purchases disabled on purpose |
| PS TV | 🧪 | Listed in the platform badge; no separate PS TV test recorded |

Legend: `✅ Working (verified on console) · 🧪 Implemented, not yet verified on console · 🟡 Partial · ❌ Not working · ➖ Not applicable · ❔ Not documented yet`

---

## 🎯 Controls

| Input | Action | Status |
| :---: | :--- | :---: |
| **Touch screen** | Game touch controls | ✅ Working |
| **Left stick / D-Pad** | Move (drags the on-screen joystick) | ✅ Working |
| **Cross (✕)** | Attack | ✅ Working |
| **Square / Triangle / Circle / R** | Skills | ✅ Working |
| **Start** | Pause | ✅ Working |
| **Select / L** | Skip (red button, top right) | ✅ Working |
| **L + R** | Show / hide the touch joystick, attack and skill buttons | 🧪 New |
| **Start + Select** | Unified `menu-extras-vita` 4-tab menu (Controls, Graphics, Performance, System) | 🧪 New |

> [!TIP]
> Every button is just a touch on a screen point, defined in `ux0:data/zenonia5ios/controls.txt` (568×320 coordinates, up to 10 buttons plus `STICK x y radius`). Remap from the Start + Select menu or edit it over FTP; no rebuild needed. Holding **Select + Start** for 2 s rotates the image (saved in `rotation.txt`).

---

## 📋 Prerequisites

1. **CFW & Plugins**: PS Vita on Custom Firmware (**Enso 3.60 / 3.65** recommended) with **kubridge** in `ur0:tai/config.txt`:
   ```ini
   *KERNEL
   ur0:tai/kubridge.skprx
   ```
2. **Shader Compiler**: `libshacccg.suprx` must be in `ur0:data/` (extract it with **ShaRKBR33D**).
3. **Game Files**: a decrypted *Zenonia 5* **1.1.3** IPA (`cryptid 0`). On a PC with Python 3 (+ `capstone`) and `ffmpeg`, clone this repo, extract `Payload/Zenonia5.app/` and run:
   ```bash
   tools/stage_data.sh path/to/Zenonia5.app
   ```
   It builds `ux0_data/zenonia5ios/`: the app bundle, `rebase.bin` / `binds.bin` and the music converted to `.ogg`.
   (`rebase.bin` and `binds.bin` are also attached to the release.)

---

## 📦 Installation

1. **Copy to the Vita** (`ux0:data/zenonia5ios/`), plus `extras/controls.txt`:
   ```
   ux0:data/zenonia5ios/
     game_app/      the app bundle (executable + data, sound/*.ogg)
     rebase.bin     relocation table for the 1.1.3 executable
     binds.bin      import slots resolved by the loader
     controls.txt   button -> touch mapping (editable over FTP)
     Documents/     created automatically — your save (zndata.dat)
     logs/          created automatically — zenonia5ios_NNN.log, one per run
   ```
2. **Install VPK**: install `zenonia5ios.vpk` with VitaShell.

### Final File Structure in `ux0:data/zenonia5ios/`

```text
ux0:data/zenonia5ios/
├── game_app/      <- App bundle (executable, data, sound/*.ogg)
├── rebase.bin     <- Relocation table for the 1.1.3 executable
├── binds.bin      <- Import slots resolved by the loader
├── controls.txt   <- Button -> touch mapping (editable over FTP)
├── rotation.txt   <- Image rotation (Select + Start held for 2 s)
├── Documents/     <- Your save (zndata.dat), created automatically
└── logs/          <- zenonia5ios_NNN.log, one per run
```

### ⚙️ Options

Pressing **Start + Select** pauses the game and opens the unified 4-tab **`menu-extras-vita`** overlay (navigable by front touch or D-Pad / Left Stick):

- **Controls**: remap buttons, toggle on-screen touch HUD (`L + R` shortcut).
- **Graphics**: aspect ratio, scaling filter, screen rotation, MSAA, and post-process shaders (`OFF / CRT / LCD / Sharpen`).
- **Performance**: FPS limit, FPS counter, and Vita power profile.
- **System**: GitHub update check and crash recovery / issue reporting.

Button-to-touch mappings are defined in `controls.txt`, and screen rotation (`Select + Start` held for 2 s) is stored in `rotation.txt`.

---

## 🐛 Known Issues

- **Title → menu is slow**: each login re-reads and rewrites the save, which takes about 1.7 s per step on the Vita's CPU, plus texture decoding of large UI sheets. v0.1 removes a fixed 1 s wait per connection, but the transition is still several seconds.
- **Frame drops in busy fights**: about 21–24 FPS against the game's 30 FPS cap; GPU time is small (≈2 ms), most of the frame is game code. Profiling is pending.
- **Online features disabled**: Gamevil Live, PvP, rankings, mail, gacha and the shop talk to an emulated server; anything beyond the login gets an empty answer and may show empty lists.
- **No in-app purchases**: the store is disabled on purpose.
- **Logs** are written to `ux0:data/zenonia5ios/logs/` (fetch them with `tools/deploy_data.py --logs`). **Crash dumps** are written by the system to `ux0:data/` (not to the game folder).

---

## 🔨 Building from Source

### Prerequisites

- [VitaSDK](https://vitasdk.org/) (`$VITASDK`) with `kubridge`, FreeType, libvorbis/libogg, libpng and zlib.
- CMake 3.14+, Python 3 with `capstone` and `fontTools` (for the tools), `ffmpeg` (music conversion).
- A decrypted 1.1.3 IPA, extracted locally (never committed; `game_app` is a symlink to the `.app`).

### Compilation Commands

```bash
git clone https://github.com/MetalSyntax/Zenonia5-psvita-port.git
cd Zenonia5-psvita-port
tools/stage_data.sh game_app
cmake -S . -B build
cmake --build build
```

### Deploy & Debug

```bash
python3 -I tools/deploy_data.py          # sync ux0_data/zenonia5ios/ to the Vita over FTP (VitaShell, port 1337)
python3 -I tools/deploy_data.py --logs   # fetch logs/zenonia5ios_NNN.log and .psp2dmp crash dumps
```

A crash at `PC = X` maps to `X - 0x98000000` in the armv7 slice (`lipo -thin armv7`, `otool -tV`); `tools/annotate.py` helps read the disassembly. Architecture and progress notes: [`PORTING_PLAN.md`](PORTING_PLAN.md) and [`port_progress.md`](port_progress.md).

---

## 📁 Project Structure

- `source/`: Mach-O loader, Objective-C/UIKit and CoreText runtime, vitaGL renderer, audio, input, `menu-extras-vita` integration (`options.c`, `options.h`), and the built-in server emulator.
- `tools/`: `stage_data.sh`, `deploy_data.py`, `annotate.py`, `merge_latin_font.py` (font merge), `iphone/z5nolive.m` (Gamevil Live override source).
- `extras/`: `ad0` LiveArea assets (`bg0.png`, `icon0.png`, `startup.png`, `template.xml` — without `pic0.png`), lightweight 3-language Vita manual (`extras/manual/en|es|pt/`), and `controls.txt`.
- `game_app/`: local symlink to the decrypted `.app` (never committed).
- `font.ttf`: bundled merged font (NanumGothic + DejaVu Sans Latin glyphs).
- `PORTING_PLAN.md`: Architecture and plan. `port_progress.md`: progress log. `RELEASE.md`: release notes.

---

## 📜 Disclaimer

**Zenonia** is a registered trademark of **Gamevil Inc. (Com2uS Holdings)**. The work presented in this repository is unofficial and is not produced, endorsed, or sanctioned by Gamevil or any affiliated entities.

This software does NOT contain original game code, binaries, copyrighted graphics, or game assets. The authors do not promote or condone piracy in any way. To play, you must provide your own legally obtained, **decrypted** copy of the iOS `.ipa`.

---

## ☕ Support My Work

This project is **free** and will stay free. If you enjoy it, a tip from **$1** helps me keep porting games to the PS Vita:

<p align="center">
  <a href="https://ko-fi.com/metalsyntax"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Support me on Ko-fi"></a>
</p>

- **Ko-fi:** [ko-fi.com/metalsyntax](https://ko-fi.com/metalsyntax)
- **PayPal:** [paypal.me/MetalSyntax](https://paypal.me/MetalSyntax)
- **Bitcoin (BTC):** `133HdCsaWxdjTfmwpgGVykByhNBV338uRc`

**Ko-fi supporters get:**
- **Early access** to new ports before their public release (test builds of upcoming projects).
- **Data preparation scripts and step-by-step guides** to set up your own game files for each new port.
- A say in which games I port next.

> Game files are never distributed. You always need your own legally obtained copy of the game.

---

## 👥 Credits

- **Zenonia 5: Wheel of Destiny** is intellectual property of **Gamevil Inc.**, built on cocos2d-x.
- **vitaGL** graphics library by [Rinnegatamante](https://github.com/Rinnegatamante/vitaGL).
- **kubridge** plugin by [Bythos](https://github.com/bythos14/kubridge).
- **FreeType**, **libvorbis**, **NanumGothic** (SIL OFL) and **DejaVu Sans** (Bitstream Vera license) fonts.
- The Mach-O loader and runtime are shared with [Ferrari-GT-Evolution-vita](https://github.com/MetalSyntax/Ferrari-GT-Evolution-vita) and [Feanor-iOS-vita](https://github.com/MetalSyntax/Feanor-iOS-vita); sibling ports: [Zenonia 4](https://github.com/MetalSyntax/Zenonia4-psvita-port), [Zenonia 3](https://github.com/MetalSyntax/zenonia3-psvita-port), [Zenonia 2](https://github.com/MetalSyntax/Zenonia2-psvita-port).
- Special thanks to the PS Vita homebrew and porting community.

---

## 📄 License

This port loader is distributed under the terms of the **MIT License**. See the [LICENSE](LICENSE) file for details. Game assets and original binaries remain the proprietary intellectual property of Gamevil Inc.
