<p align="center">
  <img src="docs/SR-Source%20Artwork.png" alt="Sonic Riders: Source Artwork" width="750">
</p>

<h1 align="center">
  Sonic Riders: Source
</h1>

<p align="center">
  <b>One source. Two riding experiences.</b><br>
  Static recompilation of <i>Sonic Riders</i> (GameCube) and <i>Sonic Riders: Zero Gravity</i> (Wii). Formerly SR-ZGS.
</p>

<p align="center">
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-GPLv3-blue.svg" alt="License: GPL v3">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/Focus-Game%20Preservation-pink" alt="Preservation Project">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/Platform-Linux%20%7C%20Windows-green" alt="Platform">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/Recompiler-DolRecomp-orange" alt="Engine">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/Chassis-ModernGekko-purple" alt="Chassis">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/Status-Experimental-B00020" alt="Experimental">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/Type-Static%20Recompilation-blueviolet" alt="Static Recompilation">
  </a>
  <a href="https://github.com/KnivesDevilish/SR-Source/stargazers">
  <img src="https://img.shields.io/github/stars/KnivesDevilish/SR-Source?style=flat&logo=github&color=yellow" alt="GitHub Stars">
  </a>
</p>

A modern static recompilation project for **Sonic Riders** (Nintendo GameCube) and **Sonic Riders: Zero Gravity** (Nintendo Wii), both played from one launcher, **Riders Terminal**, with the long-term goal of delivering a high-performance native PC experience on Linux and Windows, with Android support as a future target.

The project uses **DolRecomp** to generate native code from the original PowerPC game executable and a modified fork of **ModernGekko**, a Dolphin-derived runtime, to provide the execution environment and GameCube and Wii hardware services. The fork also contains the SR-Source launcher and its Netplay lobby. Both games run the same way, through the same runtime, launcher and settings; Zero Gravity's code was recompiled first, and Sonic Riders' is next (see [Performance Notes](#performance-notes)).

Until 0.1.4 the project was **SR-ZGS** (Sonic Riders: Zero Gravity Source) and played Zero Gravity alone. From 0.2.0 it is **Sonic Riders: Source**: see [Updating from SR-ZGS](#updating-from-sr-zgs-01x).

SR-Source aims to provide a clean, modular architecture that separates recompiled game logic, modding facilities, and hardware-agnostic platform interfaces, progressively reducing its reliance on existing emulation technology.

**Current Status:** SR-Source is an experimental hybrid static recompilation project. It still relies on ModernGekko for graphics, audio, input and system-level functionality. A fully independent native runtime is a long-term development goal.

Requires your own legally obtained copy of each game you want to play.

---

## Project Status

**Current stage: Experimental — Phase 1**

- [x] DolRecomp code generation for the Wii executable.
- [x] Integration of the generated game module with ModernGekko.
- [x] PC execution through the ModernGekko runtime.
- [x] Full game completion successfully tested using ModernGekko's JIT64 CPU core.
- [x] 60 FPS observed during developer testing using JIT64.
- [x] StaticRecomp execution path tested.
- [x] SR-Source launcher with Netplay lobby, music, patch notes and update check (English, Spanish and Japanese).
- [x] In-game menu with quick settings, the controls, screenshots and visual effects.
- [x] First public release (0.1.0) for Linux, and for Windows as an experimental build.
- [x] 0.1.1: fixes from the first reports (Windows window and icon, Direct3D, menu button).
- [x] 0.1.2: Steam Deck controls, a gamepad that stands in for a missing one, and Netplay help (firewall, logs, same-house play).
- [x] 0.1.3: a freely adjustable aspect ratio (experimental) and the launcher showing the controller or keyboard in use.
- [x] 0.1.4: the in-game menu no longer keeps the game paused while a stick is held; the last 0.1 update before 0.2.0.
- [x] 0.2.0: **Sonic Riders: Source.** Sonic Riders (GameCube) joins Zero Gravity in one launcher, Riders Terminal: a game selection screen with each game's intro, a loading screen from the launcher to the game, complete saves for both games, three visual effects (Remaster, Anime outline and CRT), 16:9 and 4:3 filling any screen, and a moving PLAY banner.
- [x] 0.2.1: Netplay's first check of the game files shows its progress on the loading screen and goes on where it stopped, a loading can be stopped (Esc, B or closing the window), and a game no longer stays in the background when the launcher is closed from the Task Manager or crashes.
- [x] 0.2.2: the launcher opens with SR-Source's icon instead of all at once, a new Netplay lobby with the banner's art, the Netplay host's router opens its port by itself (UPnP) and the lobby says whether friends can reach it, and Netplay errors say why, in a small window of the launcher.
- [x] 0.2.3: mods, on the launcher's **Mods & expansions** page: files that replace or add the games' own (also inside Zero Gravity's `.cvm` archives), texture packs, data patches, and mods' own sounds and on-screen charge meters. And on Windows, user folders with accents or letters from other languages work.
- [x] 0.2.5: mods' texture packs load before the game starts, so their textures show from the first frame; the loading screen no longer stays over other windows; and new players start with the lightest settings (the games' own internal resolution, no visual effect), so SR-Source runs well on any PC the first time. The first mod pack, [SR: ZGS Overdrive](https://knivesdevilish.github.io/SR-Source-Mods/), is on the new mods page.
- [x] Recompiled code for Sonic Riders (GameCube), as Zero Gravity has. Most of its game code lives in `_Main.rel`, which StaticRecomp doesn't recompile yet: that part runs on the dynamic recompiler.
- [ ] Improve and optimize StaticRecomp execution performance.
- [ ] Independent runtime implementation.
- [ ] Independent graphics and audio systems.
- [ ] Broader hardware and operating system testing.
- [ ] Native modding support.

### Performance Notes

The 60 FPS result was achieved with Zero Gravity, using ModernGekko's JIT64 CPU core with `MODERNGEKKO_STATICRECOMP=0`.

The StaticRecomp CPU core (`MODERNGEKKO_STATICRECOMP=1`) has also been tested with Zero Gravity, but currently exhibits significantly lower performance on the reference hardware.

Sonic Riders (GameCube) plays the same way, and has been tested with JIT64 during development. It has a recompiled module too, built from source like Zero Gravity's (see [Generate the Recompiled Game Code](#3-generate-the-recompiled-game-code)). Most of its game code lives in `_Main.rel`, a module the game loads as it starts, which StaticRecomp doesn't recompile yet: with StaticRecomp, that part still runs on the dynamic recompiler.

Improving the performance of the StaticRecomp execution path is an ongoing development goal.

These results are specific to the tested hardware and configuration and should not be considered universal performance guarantees.

What the graphics card works hardest on is the internal resolution and the visual effect: at 3840x2160 with Remaster, a modest card can run at full load, and at the games' own resolution, the default, it does far less work. If the game slows down or the card is busy, lower them in **Settings → Graphics** or in the in-game menu.

---

## 🐧 Architecture

SR-Source currently consists of three main components:

### DolRecomp

Translates the original PowerPC game executable (`main.dol`) into generated C code that can be compiled for desktop systems.

### ModernGekko

Provides the runtime environment that hosts the generated game module.

ModernGekko is based on Dolphin technology and currently provides:

- Graphics and rendering.
- Audio services.
- Controller and input handling.
- GameCube and Wii system-level functionality.

SR-Source uses a modified fork of ModernGekko: [KnivesDevilish/ModernGekko](https://github.com/KnivesDevilish/ModernGekko), branch `knives/srzgs-launcher`, based on the original [ExpansionPak/ModernGekko](https://github.com/ExpansionPak/ModernGekko) by Hyperway. The `external/ModernGekko/` submodule points to this fork. On top of the original runtime, the fork adds:

- The SR-Source launcher, Riders Terminal, which plays both games (see [The SR-Source Launcher](#-the-sr-source-launcher)).
- The game selection screen, with each game's intro, and the loading screen between the launcher and the game (see [Game selection screen](#game-selection-screen)).
- The Netplay lobby with invite codes (see [Netplay](#-netplay)).
- GameCube controller profiles written for SR-Source, with a controller tester.
- The in-game menu, visual effects and high-resolution screenshots (see [In-game menu](#in-game-menu)).
- Mods that replace or add the games' files, texture packs and data patches, without touching your copy, turned on from the launcher (see [Mods](#-mods)).
- Small runtime adjustments, such as hiding the runtime's on-screen messages and skipping redundant checks of the game files at startup.

Like the original, the fork is licensed under the GNU GPL v3.

### SR-Source integration

The project's own code connects the generated module to ModernGekko.

Current source components:

- `src/recompiled/`: Generated code produced by DolRecomp (from Zero Gravity's `main.dol`).
- `src/core/`: Project-specific hooks and replacements.
- `src/platform/`: Module staging, runtime configuration and launch integration.
- `tools/`: Build scripts and recompilation configuration.
- `external/ModernGekko/`: ModernGekko submodule.
- `game_assets/`: Extracted game files (not distributed).

The project does not yet provide its own independent renderer, audio backend or Wii system implementation.


---

## ⚙️ Prerequisites & Setup

### Requirements

- **Compiler:** C11-compatible C compiler and C++23-compatible C++ compiler (required by ModernGekko). The main SR-Source module uses C++20.
- **Build System:** CMake 3.22+ and Ninja.
- **Additional Tools:** Git and pkg-config.
- **Recompilation Tools**: [DolRecomp](https://github.com/ExpansionPak/DolRecomp) and the SR-Source fork of [ModernGekko](https://github.com/KnivesDevilish/ModernGekko) (based on [ExpansionPak/ModernGekko](https://github.com/ExpansionPak/ModernGekko)).
  - Both come with the `external/ModernGekko/` submodule: DolRecomp is built from the revision ModernGekko pins, so nothing has to be downloaded separately.
- **Game Assets**: Legally obtained NTSC-U copies of the games you want to play: *Sonic Riders: Zero Gravity* (Wii, Game ID: `RS9E8P`) and *Sonic Riders* (GameCube, Game ID: `GXEE8P`). Building the recompiled code needs Zero Gravity's extracted game files.

---

## 📝 Key Goals & Features

The long-term objective is to make SR-Source progressively more independent from its current runtime.

Potential development areas include:

- Investigating and progressively replacing runtime-dependent Wii services.
- Developing independent graphics and audio implementations.
- Improving compatibility across different PC hardware.
- Expanding configuration and customization options.
- Exploring native modding capabilities.

These are development goals, not features currently promised or available.

---

## 📁 Repository Structure

The repository is organized as follows:

```text
SR-Source/
├── database/
├── docs/                      # Launcher art, music, patch notes, complete saves and test notes
│   ├── banner/                # The PLAY banner in layers, and its layout.txt
│   └── game-select/           # The game selection screen: layers, sounds, font and layout.txt
├── external/
│   └── ModernGekko/           # SR-Source fork of the Dolphin-derived runtime (submodule)
├── game_assets/               # User-provided game files (not distributed)
├── mods/                      # Reserved for the project's own mods (players' mods go in the user directory)
├── src/
│   ├── recompiled/            # DolRecomp-generated game code
│   ├── core/                  # Optional project-specific hooks and replacements (disabled by default).
│   └── platform/              # Runtime staging and launch integration
├── tools/
│   ├── dolrecomp/
│   ├── build_tools.sh
│   └── package_release.sh     # Packs a release build (see Making a Release)
├── .github/workflows/         # release.yml: Linux and Windows release builds
├── CMakeLists.txt
├── CMakePresets.json
└── LICENSE
```

---

## 💻 Platform Status

SR-Source is currently in an experimental development stage.

- **Linux:** Current development and testing platform. Tested on Bazzite Linux with Wayland.
- **Windows:** Each release includes a Windows build, made by GitHub Actions. The first reports say it runs well; it is still marked **experimental** until it gets more testing, so reports are very welcome. If Vulkan doesn't start on your PC, choose **Direct3D 11** in **Settings**.
- **Steam Deck:** Add SR-Source (`SR-Source` from the Linux download) as a non-Steam game. The Steam button never reaches the game, so open the in-game menu with **⧉** (View). Since 0.1.2 the game reads the Deck's own controls when it doesn't find the controller the launcher chose: Steam shows them to the launcher and to the game under different names.
- **Android:** Long-term development target. No working Android build is currently provided.

For detailed hardware specifications, graphics settings, CPU execution modes and performance results, see [TESTING.md](docs/TESTING.md).

This is an observed test result, not a universal performance guarantee. Actual performance may vary depending on hardware, runtime configuration and future changes.

---

## 📦 Downloading a Release

Ready-to-play builds are on the [Releases](https://github.com/KnivesDevilish/SR-Source/releases) page. They contain the launcher and the runtime, never the games: you still need your own copy of each game as an ISO, WBFS or RVZ image (a GameCube `.gcm` dump is an ISO: rename it to `.iso`). See [Required Game Copy](#required-game-copy).

**Linux** (`SR-Source-<version>-linux-x86_64.tar.gz`):

```bash
tar -xzf SR-Source-0.2.0-linux-x86_64.tar.gz
cd SR-Source-0.2.0-linux-x86_64
./SR-Source
```

It is built on Ubuntu 24.04, so it needs a distribution at least that recent (glibc 2.39 or newer), a graphics driver with Vulkan or OpenGL, and PulseAudio or PipeWire for the sound.

**Windows** (`SR-Source-<version>-windows-x64.zip`, experimental): extract the whole zip to a folder of its own and open `SR-Source.exe`. It needs 64-bit Windows 10 or 11. The programs aren't signed, so Windows SmartScreen may warn the first time: choose **More info → Run anyway**.

In both, keep the folder's files together (the launcher starts `moderngekko-run` beside it). The first time, open **Game Files**, choose your disc image and press **Extract Game**, once for each game you have; then press **LAUNCH** on the **PLAY** page and choose the game. Settings, saves, screenshots and logs go to the SR-Source user directory: `~/.local/share/sr-source` on Linux, `%LOCALAPPDATA%\sr-source` on Windows. Each package has a `.sha256` file to check the download.

The downloads play with the JIT64 CPU core. StaticRecomp needs the recompiled game module, which is made from your own copy of the game's code and therefore isn't distributed: build SR-Source from source to try it with Zero Gravity (see [Building & Getting Started](#-building--getting-started)).

### Updating from SR-ZGS (0.1.x)

SR-ZGS became **Sonic Riders: Source** in 0.2.0. Download the new release into a folder of its own; nothing has to be copied by hand:

- **Your settings, saves, screenshots and extracted game** move by themselves from the old user directory (`~/.local/share/sr-zgs`, `%LOCALAPPDATA%\sr-zgs`) to the new one (`sr-source`) the first time you open SR-Source. If the old folder can't be moved, SR-Source uses it where it is. The old program folder can be deleted afterwards.
- **Windows:** the launcher is now `SR-Source.exe`. The firewall asks again the first time you host Netplay from the new folder, as with every new release folder: allow it as before (see [If your friends can't connect](#if-your-friends-cant-connect)).
- **Steam and Steam Deck:** a non-Steam shortcut to `SR-ZGS` keeps opening the old version. Add `SR-Source` again, or change the shortcut's target to it.
- **The repository** moved from `KnivesDevilish/SR-ZGS` to [KnivesDevilish/SR-Source](https://github.com/KnivesDevilish/SR-Source); GitHub sends the old links to the new place, and the 0.1.x launchers' update check still finds the new releases. In a clone made before, point it at the new address:

  ```bash
  git remote set-url origin https://github.com/KnivesDevilish/SR-Source.git
  ```

---

## 🚧 Game Asset Setup

SR-Source does not distribute copyrighted game executables or assets. You must provide your own legally obtained copy of each game you want to play.

### Required Game Copy

| Game | Platform | Release | Game ID |
| --- | --- | --- | --- |
| Sonic Riders: Zero Gravity | Nintendo Wii | NTSC-U | `RS9E8P` |
| Sonic Riders | Nintendo GameCube | NTSC-U | `GXEE8P` |

- A clean, unmodified disc dump is recommended.
- One game is enough: the launcher greys out the one you don't have.
- Other releases (PAL, Japanese) and other platforms (PS2, Xbox, PC) aren't supported.

### Extracting Game Files

This is for building from source: the recompiled code is made from Zero Gravity's files in `game_assets/`. To play, the launcher extracts the games itself (see [Extracting with the Launcher](#extracting-with-the-launcher)).

1. Extract the contents of your Wii disc image using a suitable tool, such as Dolphin Emulator, Wiimm's ISO Tools or CleanRip.
2. Place the extracted game directory inside `game_assets/`.
3. Preserve the original directory structure.

The expected directory layout is:

```text
game_assets/
├── sys/
│   ├── main.dol
│   └── boot.bin
└── files/
```

The build configuration expects the extracted game root to contain both `sys/` and `files/`.

> [!NOTE]
> This repository does not provide or distribute any copyrighted game binaries or assets. You must extract the required game files from your own legally obtained copy, including `main.dol` and the required game data directories, to build and run SR-Source.

### Extracting with the Launcher

The launcher's **Game Files** page can also extract the games. Select your disc image and press **Extract Game**: the launcher checks which game the disc is (`RS9E8P` or `GXEE8P`) and extracts it once into the SR-Source user directory (`~/.local/share/sr-source/games/<Game ID>` on Linux, `%LOCALAPPDATA%\sr-source\games\<Game ID>` on Windows), where it is reused every time you play. **INSTALLED GAMES** shows which ones are ready.

**Complete save:** the **Game Files** page can also install, for each game, a save with the whole game completed at 100%, everything unlocked. Play once first, until the game makes its own save; then press **Install complete save**. Your save is copied first to `SaveBackups/<Game ID>/` in the user directory, and **Restore my save** brings it back. The complete saves are in `docs/complete-save/`, with only the games' save data:

- **Zero Gravity:** `0_Games.sav`, without the save's `banner.bin`, which holds the game's own icon and banner; your game's save keeps the one it made.
- **Sonic Riders:** `GXEE8P/8P-GXEE-SONICRIDERS_GAMEDATA_01.gci`, the save on the GameCube memory card (`GC/USA/Card A` in the user directory), with its picture and icon left blank, since they are the game's own art; the launcher puts in the ones of your own save. Restoring touches that save alone: the other saves on the card stay as they are.

Building the recompiled code (step 3 below) reads `main.dol` from `game_assets/` by default. If you already extracted the game with the launcher, you can point the build at that copy instead of extracting it twice:

```bash
ASSETS_DIR="$HOME/.local/share/sr-source/games/RS9E8P" bash tools/dolrecomp/recompile.sh
cmake --preset quick -DSRZGS_GAME_ROOT="$HOME/.local/share/sr-source/games/RS9E8P"
```

`bash tools/preflight.sh "$HOME/.local/share/sr-source/games/RS9E8P"` checks that a folder has the expected layout and the same `main.dol` as the recompiled code.

---

## 🚀 Building & Getting Started

### Prerequisites

SR-Source requires the following tools:

- Git
- CMake 3.22 or newer
- Ninja
- A C/C++ compiler
- `pkg-config`

Make sure these dependencies are installed in the environment where you intend to build the project.

On Linux, `tools/build_tools.sh --chassis` checks the system libraries the runtime and the launcher need before it starts the long build, and prints the install command for Ubuntu/Debian and Fedora when something is missing. The launcher's music plays through PulseAudio (PipeWire's PulseAudio support works too).

**Linux users:** You can build SR-Source directly on your distribution if the required dependencies are installed. Alternatively, you can use [Distrobox](https://distrobox.it/) to work inside a separate development environment.

If you use Distrobox, enter your container before running the commands below. For example:

```bash
distrobox enter my-distrobox
```

### 1. Clone the Repository

Clone SR-Source with all its required submodules:

```bash
git clone --recursive https://github.com/KnivesDevilish/SR-Source.git
cd SR-Source
```

### 2. Build DolRecomp and ModernGekko

Build the recompilation tools and the ModernGekko runtime:

```bash
bash tools/build_tools.sh --chassis
```

### 3. Generate the Recompiled Game Code

Run the recompilation script once for each game you want to play with StaticRecomp. It reads the game from the copy the launcher extracted (see [Extracting with the Launcher](#extracting-with-the-launcher)), so extract it first:

```bash
bash tools/dolrecomp/recompile.sh          # Sonic Riders: Zero Gravity (RS9E8P)
bash tools/dolrecomp/recompile.sh GXEE8P   # Sonic Riders (GXEE8P)
```

The generated code is placed in `src/recompiled/<Game ID>/`, and step 4 builds one module for each game there (`gRS9E8P_recomp`, `gGXEE8P_recomp`).

DolRecomp's LLVM backend can be tried instead of the C one by putting `BACKEND=llvm` before the command, when LLVM 19 or 20 is installed (`tools/build_tools.sh` then builds DolRecomp with it). It is experimental: Zero Gravity doesn't get past its first black screen with it yet.

### 4. Configure and Build SR-Source

SR-Source provides two CMake presets. Choose the one that best fits your needs.

**Quick preset:**

Intended for development iterations. Uses `-O1` for generated game code.

```bash
cmake --preset quick
cmake --build --preset quick
```

**Release preset:**

Intended for optimized builds. Uses `-O2` for generated game code.

```bash
cmake --preset release
cmake --build --preset release
```

### 5. Launch SR-Source

#### Using the Launcher

`tools/build_tools.sh --chassis` also builds the SR-Source launcher, and step 4 copies the recompiled module next to it, in `build/chassis/`. To play through the launcher:

```bash
cd build/chassis
./SR-Source
```

The first time, open **Game Files** and extract your copy of the game (see [Extracting with the Launcher](#extracting-with-the-launcher)), then press **PLAY**. See [The SR-Source Launcher](#-the-sr-source-launcher) for what each page does.

The commands below start the game directly from the build, without the launcher, which is useful during development.

SR-Source supports two CPU execution modes through the ModernGekko runtime. Both modes use the same runtime integration but execute the game's CPU code differently.

The following examples use the Quick preset. Replace `quick` with `release` to launch a Release build instead.

#### JIT64 Mode

To launch SR-Source using ModernGekko's JIT64 CPU core:

```bash
MODERNGEKKO_STATICRECOMP=0 cmake --build --preset quick --target srzgs_run
```

This is the execution mode used during developer testing in which the game was observed running at 60 FPS.

#### StaticRecomp Mode

To launch SR-Source using the StaticRecomp CPU execution path:

```bash
MODERNGEKKO_STATICRECOMP=1 cmake --build --preset quick --target srzgs_run
```

This execution mode is currently under performance investigation and may run significantly slower on some hardware.

#### Choosing the CPU Core

The selected CPU core is saved in the runtime configuration file, `config.ini`, inside the SR-Source user directory (`~/.local/share/sr-source/config.ini` on Linux):

```ini
[Core]
cpu_core=jit64
```

- `jit64` (default): ModernGekko's JIT64 CPU core, the validated full-speed mode.
- `staticrecomp`: runs the recompiled game module. Experimental. Without the module (as in the release downloads), the runner plays with JIT64 instead and says so in its log.

The SR-Source launcher exposes the same option under **Settings → CPU core**.

When the `MODERNGEKKO_STATICRECOMP` environment variable is set, it takes priority over `config.ini`, both for the launcher and for `srzgs_run`. This makes it possible to test a mode without changing the saved setting, as in the commands above. If neither specifies a core, JIT64 is used.

At startup the runner reports the core it is using, for example `cpu core: JIT64 (from config.ini)`. It appears in the terminal, or in `Logs/ModernGekko.log` inside the user directory when the game is started from the launcher.

In Netplay, every player uses the host's CPU core. JIT64 is recommended, especially when players are on different systems (Windows and Linux).

#### Controls

SR-Source plays with a GameCube controller in port 1: Sonic Riders is a GameCube game, and Zero Gravity's Wii version supports the GameCube controller alongside the Wii Remote. Both games use the same profile. The launcher writes its mapping to `Config/GCPadNew.ini` in the user directory the first time a gamepad is available, and **Controls → Replace with generated GameCube profile** writes it again. The first controller also answers to the keyboard:

| GameCube | Gamepad | Keyboard |
| --- | --- | --- |
| A | Bottom face button (A / Cross) | S |
| B | Right face button (B / Circle) | D |
| X | Left face button (X / Square) | A |
| Y | Top face button (Y / Triangle) | W |
| Z | Right trigger (RT / R2) | Q |
| L | Left shoulder (LB / L1) | Left Shift |
| R | Right shoulder (RB / R1) | E |
| Start | Start | Enter |
| Control stick | Left stick | Arrow keys |
| C-stick | Right stick | — |
| D-pad | D-pad | — |

The SR-Source controller drawing also has three extra buttons that the GameCube controller doesn't:

| SR-Source extra | Gamepad | Keyboard |
| --- | --- | --- |
| C | Left trigger (LT / L2) | — |
| − (Select) | Back / Select (View, Share, −, ⧉) | Backspace |
| Menu | Guide / Home | M |

The game doesn't receive them: the profile stores them as `Extra/C`, `Extra/Select` and `Extra/Menu`, which the game's controller ignores. **Menu** and **−** open the [in-game menu](#in-game-menu) (− too because Steam, the Xbox Game Bar and the Steam Deck often take the Guide button before the game sees it); C is kept for SR-Source features and mods later. **Controls → Button mapping** shows the drawing of the controller and of the keyboard and lights up whatever is pressed, extra buttons included.

On Linux the keyboard is read through X11, which the launcher uses by default. The first GameCube controller stays connected when the gamepad is unplugged, so the keyboard keeps working on its own. The emulated Wii Remote is left disconnected (`Source = 0` in `Config/WiimoteNew.ini`, checked every time the game starts), so keys don't also press Wii Remote buttons such as HOME. Without any gamepad, the launcher writes the profile for the keyboard alone (**Controls** shows *Keyboard only*); a gamepad connected later is added to the same profile and the keys keep working. A gamepad can report a different name depending on how it is connected (for example over USB and over Bluetooth, or Steam's virtual gamepad on a Steam Deck); when the configured one is missing and another gamepad is connected, the launcher switches the profile to the first one and keeps the mapping. The game does the same on its own: when the profile's gamepad isn't connected (or the profile is for the keyboard alone), it reads the first connected gamepad that no other player uses, as it starts and whenever a gamepad is plugged in or out, and notes it in `Logs/ModernGekko.log`; the profile itself stays as it was.

### Making a Release

`.github/workflows/release.yml` builds the Linux and Windows packages on GitHub's machines with `tools/build_tools.sh --chassis` (without DolRecomp: `SRZGS_SKIP_DOLRECOMP=1`) and `tools/package_release.sh`. Before packing, `tools/check_unicode_paths.sh` checks that SR-Source works in a folder named with letters from several languages (on Windows, a user folder with an accent once broke the extraction and the game's start). Run it from the repository's **Actions** tab (**Release → Run workflow**) to get both packages as the run's artifacts, or push a tag that matches `project(SR_SOURCE VERSION ...)` in `CMakeLists.txt` to also get a draft release with them and the patch notes:

```bash
git tag v0.2.0
git push origin v0.2.0
```

`tools/package_release.sh` also packs a local build: after `tools/build_tools.sh --chassis` it writes `dist/SR-Source-<version>-linux-<arch>.tar.gz` and its `.sha256`. It never packs game files or the StaticRecomp module.

### Build Configuration Notes

- **Quick:** Uses `-O1` for generated game code and is intended for faster development iterations.
- **Release:** Uses `-O2` for generated game code and is intended for optimized builds.
- Both presets support the JIT64 and StaticRecomp CPU execution modes.
- The 60 FPS result mentioned above refers to developer testing with JIT64 mode. Performance may vary depending on hardware and configuration.

Build scripts, dependencies, and runtime behavior may change as the project evolves.

---

## 🎮 The SR-Source Launcher

The launcher, **Riders Terminal**, is the program players open to play SR-Source. It is part of the ModernGekko fork and is built as `build/chassis/SR-Source`. Its window is 1280x720, or as big as fits a smaller screen (larger on a screen with a display scale above 100%), and most pages show their panels in two columns so they fit without scrolling.

- **PLAY:** shows whether each game is ready (**GAME READY** or **NOT INSTALLED**) and starts it, alone or through Netplay. **LAUNCH** opens the [game selection screen](#game-selection-screen). The banner at the top moves: the checkered flag waves, Sonic floats, the layers lean with the mouse, and the Sonic Riders and Zero Gravity logos take turns every 10 seconds (its layers and their `layout.txt` are in `docs/banner/`). Summary cards show the time played, the controller (with a drawing of an Xbox, PlayStation or Nintendo controller, any other gamepad, or the keyboard), the display settings and how many mods are on, and the **PATCH NOTES** panel shows what changed in this version.
- **Settings:** CPU core, graphics backend (Vulkan or OpenGL; on Windows also Direct3D 11 and 12, and the launcher suggests another one if the chosen backend can't start), internal resolution, screenshot resolution, visual effect, game volume, aspect ratio (see [Aspect ratio](#aspect-ratio)), window size, fullscreen and FPS in the window title. Changes are saved right away and apply the next time you press **PLAY**; the visual effect, the internal resolution and the game volume can also be changed while playing, in the [in-game menu](#in-game-menu). The first time, SR-Source starts with its lightest settings, so it runs well on any PC: the games' own internal resolution (640x528) and no visual effect. A higher internal resolution or an effect looks better and asks more of the graphics card; raise them while the game keeps 60 FPS, which the window's title shows.
- **Window size** (Settings → Display) is the game window's size when it isn't fullscreen. **Automatic**, the default, fits it to your screen: a 16:9 window about 85% of the primary monitor, in its middle. 960x540 to 2560x1440 are fixed sizes; one that doesn't fit your screen becomes the automatic one. How sharp the game looks is the internal resolution, not the window size: a small window with a high internal resolution looks very sharp.
- **Controls:** chooses the controller, writes its GameCube profile (see [Controls](#controls)) and shows a tester that lights up whatever is pressed.
- **Game Files:** extracts your own copy of each game and installs the complete saves (see [Extracting with the Launcher](#extracting-with-the-launcher)).
- **Mods & expansions:** lists each game's mods (texture packs and data patches included), with a box to turn each one on or off, the code mod packages (`.mgm`), and any folder that can't be used, with the reason. It shows the folder mods go in (`Mods` in the SR-Source user directory), with buttons to open it and to refresh the list, and presents the planned custom expansions (see [Future Ecosystem & Expansion Plans](#-future-ecosystem--expansion-plans)). See [Mods](#-mods) for how to install and make mods. SR-Source doesn't come with any mods.
- **Credits:** the people and projects SR-Source is built on, their licenses, and the version check.

**With a gamepad.** The launcher works with a gamepad as well as with the mouse and keyboard: the D-pad or the left stick moves, **A** chooses and **B** goes back to the sidebar; **LB** and **RB** change the page, the right stick scrolls, and **right** goes from the sidebar into the page. While a gamepad is in use, the bottom right corner shows its buttons as the controller prints them (Xbox, PlayStation or Nintendo). With the keyboard, the arrow keys move, **Enter** (or Space) chooses, **Escape** goes back, **Q** and **E** change the page, and the corner shows those keys instead. The bottom left corner draws what the game reads: the controller, or the keyboard when no gamepad is connected. Choosing **Controls** in the sidebar starts testing the controller, so its buttons only light up the drawing: hold **B** (or press Escape) to stop testing and move through the page. **LB** and **RB** pass through **Controls** without testing; press the top face button there (**Y**, the triangle on PlayStation) or **Test buttons** to start the test. The Netplay lobby works with a gamepad too.

The bottom of the sidebar holds the language menu: English, Spanish, Japanese, or the system's language. The patch notes follow the chosen language. The launcher and the Netplay lobby each play their own music track; its volume is in **Settings → Audio**, next to the game's.

Settings, controls and visual effects are the same for both games. **TIME PLAYED** adds up both, and the **Screenshots** page shows the screenshots of both.

### Game selection screen

**LAUNCH** opens a screen split in two: Sonic Riders on the left, Zero Gravity on the right. The halves slide in, the divider drops between them, and the logos and **CHOOSE YOUR GAME** come in. The selected game's border glows, its logo breathes and its characters float a little more; the other one dims.

- **Change game:** left and right (or A and D), the D-pad or the left stick, or the mouse over a half.
- **Choose:** Enter, Space, **A** (the cross on PlayStation) or a click. The chosen half flashes and comes closer, and everything fades to black as the game starts.
- **Go back:** Escape or **B**.
- A game you haven't extracted is grey, with **NOT INSTALLED**, and shakes when you choose it.
- The screen starts on the game you played last, and the hints at the bottom follow what you used last: the keyboard or the gamepad.
- Its sounds are made for SR-Source (synthesized, no audio from the games) and follow the music volume.

**Intros:** stay on a game for about five seconds and its intro plays in the screen's frame, with its logo kept on top: the opening's cuts of your own extracted game (`TITLE_G.SFD` for Sonic Riders, `OPENING.SFD` inside `Image3.cvm` for Zero Gravity), silent, with the launcher's music still playing. Any key or button, or moving the mouse, goes back to the choice. SR-Source carries no video, only the numbers of the frames to show; the videos are decoded with [pl_mpeg](https://github.com/phoboslab/pl_mpeg). The pictures, sounds, font and `layout.txt` of the screen are in `docs/game-select/`.

**From the launcher to the game:** the launcher fades to black and a loading screen shows the game's logo while the music fades out. The game window then opens where the launcher was, centred on it, and the launcher steps aside once the game's first picture is on screen. When you close the game, the launcher comes back the same way.

### Aspect ratio

**Settings → Display → Aspect ratio** decides the picture's shape. 16:9 and 4:3 fill the window, whatever its shape, with no bars beside the picture (unless you give 4:3 a border, below):

| Choice | What you see |
| --- | --- |
| 16:9 (Widescreen) | The default. The game draws in widescreen, stretched to fill your window (on a 16:9 screen, nothing changes). Sonic Riders, made for 4:3, is stretched to fill it too, as Dolphin's Stretch to Window does |
| 4:3 | The games' original 4:3 picture, menus and HUD included, stretched to fill the window, as Dolphin's Stretch to Window does; or, with a 4:3 border, in its own shape with the border beside it |
| Custom (experimental) | A shape you type or pick, from 1:1 to 6:1 (such as 16:10, 21:9 or 32:9); in a window of another shape, bars fill the rest |

16:9 and 4:3 stretch the whole picture, characters included, as it is. Custom instead keeps the race's proportions: it is the game's 3D view that widens or narrows (Dolphin's widescreen hack), not the picture that stretches. Where it shows the race wider than the game draws it, something at the very edge of the screen can sometimes appear or disappear suddenly, since the game doesn't draw what it thinks is out of view: hence experimental. In Netplay, everyone plays with the host's 16:9 or 4:3 choice, and each picture fills its own window.

**4:3 borders:** with 4:3 chosen, **Settings → Display → 4:3 borders**, or the in-game menu's **Quick settings**, can put a moving picture beside the game: **Green grid** (the title screen's green walls) or **White grid** (its white room), their grids sliding as on the title screen, or **Random**, one of them each time the game opens. With a border, the game keeps its 4:3 shape and the border fills the rest of the window; with **None**, the default, the picture fills the window as above. Nothing changes in 16:9 or Custom, and in Netplay only you see your border. The pictures are in `docs/borders/`, drawn by `tools/make_game_borders.py`.

Until 0.1.4 there were also **Stretch** and **Ultrawide**, which become 16:9 (now Stretch is what 16:9 does; for Ultrawide's wider race, choose Custom with your screen's shape).

### In-game menu

While playing, press **M** on the keyboard, or **Guide / Home** or **Select** (View, Share, −, ⧉) on the gamepad (the **Menu** and **−** buttons of the SR-Source controller), to open the menu. In solo play the game pauses. Move with the D-pad, the control stick or the arrow keys, choose with **A** (S on the keyboard) and go back with **B** (D); the same button again closes it. The line at the bottom of the menu shows those buttons as your controller prints them (Xbox's A and B, PlayStation's cross and circle, a Nintendo pad's B and A), or as keyboard keys if the keyboard was the last thing you pressed; if you remap A or B in your controller profile, it shows the new ones.

- **Continue** goes back to the game.
- **Quick settings** change the visual effect, the internal resolution, the game's volume, for a 4:3 game its border, and where the FPS counter shows. Choose a row and press left or right (A goes round the choices): the change shows at once, even with the game paused, and the launcher keeps it for next time.
- **See controls** shows what each button of the GameCube controller is on your gamepad and on the keyboard, as your controller profile has them.
- **Take screenshot** takes a screenshot at high resolution (see below); the menu stays open.
- **Back to the launcher** closes the game and shows the launcher again.
- **Quit game** closes the game and the launcher.

The last two ask first, since progress the game hasn't saved is lost. In Netplay the match keeps going behind the menu, the game gets no input from you while it is open, and **Back to the lobby** ends the match for every player.

The menu has the launcher's sounds: as it opens and closes, as you move, choose and go back, and as a quick setting changes. They follow the launcher's music volume (**Settings → Launcher and lobby music**): at Off, the menu is silent.

**FPS counter:** **Settings → Display → FPS counter**, or the menu's **Quick settings**, puts a small counter in a corner of the game: the frames per second (green-yellow at 60, amber and then red as they drop), the milliseconds per frame and a line of the last two seconds or so of frames. It costs the game next to nothing and hides while the menu is open. It starts hidden; choosing its corner from the menu lets you see whether it covers part of the game's HUD. The window's title no longer shows the FPS.

**Visual effects** are drawn over the game's picture, in one pass, so they run on integrated graphics such as a laptop's:

| Effect | What it does |
| --- | --- |
| Remaster | Crisper detail, richer colors, glowing lights and soft shadows in the corners, like a remaster |
| Anime outline | Clean ink lines and flat, bright colors, like an anime |
| CRT | Scanlines and darker corners, like an old TV |

An effect only sees the finished picture, not what is in it. So **Remaster** shades what is darker than its surroundings (corners, creases, the space under things), an ambient-occlusion look worked out from the picture rather than from the scene's depth, and **Anime outline** draws its lines around everything on screen with a clear edge (characters, the track, the menus), not around the characters alone; soft shading and most textures get no line.

Until 0.1.4 there were more effects. Remaster has what Bloom, Vivid colors and Sharpen did: if one of them was chosen, Remaster is chosen instead; Chromatic aberration and Smooth edges (FXAA) become none.

**Screenshots:** press **F9**, or choose **Take screenshot** in the menu. They are taken at **Settings → Graphics → Screenshot resolution** (1920x1080 by default, up to 5120x2880), whatever the internal resolution, and never below it: the game is drawn at that resolution only for the few frames the picture needs, then goes back to its own, and the setting doesn't change. A paused game runs those frames without sound or input and pauses again, so the picture is of a moment a fraction of a second later. A message at the bottom of the screen says when the picture is saved and its size. Screenshots are PNG files named `SR-Source_0001.png`, `SR-Source_0002.png` and so on, in `ScreenShots/<Game ID>/` inside the user directory (`~/.local/share/sr-source/ScreenShots/RS9E8P/` for Zero Gravity on Linux, `GXEE8P/` for Sonic Riders). As with Dolphin's own, they show the game's picture without the visual effect or the menu. A high resolution needs more video memory: if screenshots fail, choose a lower one.

The launcher's **Screenshots** page shows them, newest first, without opening any other program: choose one to see it large, go to the next or previous one with the arrow keys or the buttons, and delete one you don't want. **Open folder** opens the folder they are in.

SR-Source has no savestates: the game window has no savestate keys and the launcher doesn't offer them, so the game is played through as on the console. The game window keeps **F9** (a screenshot, as above), **F10** (pause), **Alt+Enter** (fullscreen) and **Ctrl+Esc** (close the game; on Windows, where Ctrl+Esc opens the Start menu, use **Alt+F4** or the window's close button).

**Updates:** the launcher compares its version with the newest release published on [GitHub](https://github.com/KnivesDevilish/SR-Source/releases), when it opens (this can be turned off on the **Credits** page) or when you press **Check for updates**. It never downloads or installs anything: when a newer version exists, it only opens the download page in your browser.

The launcher keeps its settings in `config.ini` inside the SR-Source user directory (`~/.local/share/sr-source/` on Linux, `%LOCALAPPDATA%\sr-source\` on Windows), together with the controller profile, saves and logs.

---

## 🌐 Netplay

Netplay lets up to four players race together. On the launcher's **PLAY** page, one player presses **Host Netplay** and the others **Join Netplay**; everyone then waits in the Netplay lobby until the host starts the match. The lobby is in the title screen's white room, its grids running, with SR-Source's logo over NETPLAY on the left, the chat under them, and the lobby itself on a dark card on the right. Both have a **Game** row: everyone chooses the same game as the host. There are two ways to connect:

- **Invite code** (default): the host gets an 8-character code (numbers and the letters a–f) to share with friends, who type it in **Join Netplay**. Nobody sees anybody else's IP address. Codes are handed out by the public server of the Dolphin project (`stun.dolphin-emu.org`); `invite_server` in the `[Netplay]` section of `config.ini` can name another one.
- **Direct IP:** friends connect to the host's address and UDP port (2626 by default). It is meant for players on the same network or on [Tailscale](https://tailscale.com/).

> [!WARNING]
> Anyone who sees an invite code can join the room, and an IP address identifies your connection. Don't show either one on stream or post them publicly.

Every player needs the same SR-Source release, the same game files and the same [mods](#mods-and-netplay) on. Everyone plays with the host's CPU core and the host's 16:9 or 4:3 choice; JIT64 is recommended, especially when players are on different systems.

The first time a player opens the Netplay lobby with a game, SR-Source reads all of that game's files to make sure everyone has the same ones: several GB, which can take a few minutes, longer on a hard disk. The loading screen shows how far it has got, what has been read is kept even if the loading is stopped, and later lobbies only read the files that changed. **Esc** or **B** (after a few seconds), or closing the launcher's window, stops the loading. If the launcher is closed from the Task Manager or crashes, the game it started ends with it instead of staying in the background.

Netplay is part of the experimental build and has had limited testing so far.

### If your friends can't connect

- **Same release:** everyone needs the same SR-Source version (the launcher's **Credits** page and the patch notes show it). Linux and Windows players can play together.
- **Same mods:** everyone needs the same mods on, in the same order; texture packs don't count (see [Mods and Netplay](#mods-and-netplay)).
- **In the same house:** use **Direct IP** with the address the host's lobby shows under **At home** (the first one, when there are several). Invite codes go out to the internet and back, which many routers don't allow between two computers behind them.
- **The host's firewall** has to let the game in:
  - **Windows:** the first time someone hosts, Windows asks whether to allow `moderngekko-run`: tick **Private** and **Public** networks and choose **Allow**. If the question was closed or missed, press **Allow the game in the Windows firewall** in **Host Netplay**; Windows asks for permission once. By hand: **Windows Security → Firewall & network protection → Allow an app through firewall → Change settings**, tick **Private** and **Public** for `moderngekko-run` (or add `moderngekko-run.exe` from the SR-Source folder with **Allow another app...**).
  - **Linux:** when the system has a firewall (firewalld on Fedora, Bazzite and others; ufw on Ubuntu, Linux Mint and others), open the UDP port, 2626 by default. Run it on the system itself, not inside a Distrobox or Toolbx container:

    ```bash
    # firewalld (Fedora, Bazzite...)
    sudo firewall-cmd --permanent --add-port=2626/udp && sudo firewall-cmd --reload
    # ufw (Ubuntu, Linux Mint...)
    sudo ufw allow 2626/udp
    ```
- **From different houses:** the host's computer asks its router to open the UDP port (UPnP), and the host's lobby says how it went, under the invite code or the addresses:
  - **Your router opened the port:** friends in other houses can reach the host.
  - **Shared connection (CGNAT)** or **Your router kept the port closed:** they may not. If they can't get in, another player hosts, ideally one whose lobby says the port is open. Invite codes can still work between two such connections, but mobile data and some internet providers don't allow it.
  - Nothing: the router didn't answer (UPnP may be turned off in its settings).

  As a last resort, everyone can join the same [Tailscale](https://tailscale.com/) network and connect with **Direct IP** to the host's **Internet (Tailscale)** address.
- **Reports:** after a failed attempt, `Logs/ModernGekko.log` in the user directory says why: whether the invite server answered, what the host's router answered, how long the connection was tried and the host's addresses (a public address is left out). The error window's **Open the log folder** opens its folder. Attach the log of the host and of the player who couldn't join.

---

## 🔧 Mods

A mod changes the game's files when the game starts: each file in the mod takes the place of the game's file with the same name and folder, or is added if the game doesn't have one. This happens in memory, so your extracted game is never changed: turn the mod off and the game is as it was. A mod can also be a [texture pack](#texture-packs), which changes how the game looks, or carry [data patches](#data-patches), which change values inside the game's files, such as an Extreme Gear's stats.

### Installing a mod

1. Copy the mod's folder into `Mods` in the SR-Source user directory: `~/.local/share/sr-source/Mods` on Linux, `%LOCALAPPDATA%\sr-source\Mods` on Windows. **Mods & expansions → Open folder** opens it.
2. Open **Mods & expansions** in the launcher (press **Refresh** if the page was already open). The mod is listed under its game, with a box. Hover over it, or select it with the controller, to see its version, author, description and folder.
3. Tick the box. It is saved right away and applies the next time you press **PLAY**; the **MODS** card on the **PLAY** page says how many are on.

Only the mods made for the game being started are used. If two mods change the same file, the one turned on last wins.

The launcher keeps the mods that are on in the `[Mods]` section of `config.ini`, in the user directory: one `mod=<folder name>` line each, in the order they apply. A `Mods` folder next to the launcher works too; a mod in the user directory takes the place of one with the same folder name there.

### Making a mod

A mod is a folder with a `mod.ini` file and a `files` folder, a `textures` folder (a [texture pack](#texture-packs)), a `patches.ini` file ([data patches](#data-patches)), or several of them:

```text
Mods/
└── my-first-mod/
    ├── mod.ini
    └── files/              # laid out as the game's own files folder
        └── 10SONIC.DAT
```

`mod.ini` says what the mod is:

```ini
name=My first mod
game=GXEE8P
version=1.0
author=Your name
description=One line saying what it changes.
```

- `game` is required: the 6-character ID of the game the mod is for, `GXEE8P` for Sonic Riders or `RS9E8P` for Sonic Riders: Zero Gravity (the names of the folders in `games/` in the user directory).
- `name` is what the launcher shows; without it, the launcher shows the folder's name. `version`, `author` and `description` are optional and are shown with it.
- Lines that start with `#` or `;` are comments.

The folder's name is how `config.ini` refers to the mod, so keep it short and don't rename it once the mod is shared: players would have to turn it on again.

`files` mirrors the game's own `files` folder, which the launcher extracted to `games/<Game ID>/files` in the user directory. To replace `games/GXEE8P/files/10SONIC.DAT`, the mod has `files/10SONIC.DAT`; a file inside one of the game's folders goes in a folder with the same name in the mod. Capital letters in the names don't matter. Put in only the files you change, never a copy of the game: a mod that is shared must contain only your own work.

To check that it works, play once and look for these lines in `Logs/ModernGekko.log`, in the user directory:

```text
mods: My first mod 1.0 (my-first-mod) is on
mods: my-first-mod: 1 file(s)
```

A folder that has a `mod.ini` but can't be used (it has no `game=` line, or no `files` folder, `textures` folder or `patches.ini`) is shown in orange on the **Mods & expansions** page, with the reason, and the log says the same.

### What each game lets you change

- **Sonic Riders (`GXEE8P`)** keeps its files loose (`00.DAT`, `10SONIC.DAT` and many more, some of them in numbered folders), so a mod can replace them one by one.
- **Sonic Riders: Zero Gravity (`RS9E8P`)** keeps almost everything inside three archives, `Image1.cvm`, `Image2.cvm` and `Image3.cvm` (its music is in `Image2.cvm`, for example `B11_OPTION.ADX`). A mod changes a file inside one by putting it in a folder named after the archive: `files/Image2.cvm/B11_OPTION.ADX`. See [Files inside a .cvm](#files-inside-a-cvm).

Code files (`.rel` and `.dol`) in a mod are used with the JIT64 CPU core, the default. With StaticRecomp they are left out, because the recompiled module is the game's own code; the log says how many.

### Files inside a .cvm

```text
Mods/
└── option-music/
    ├── mod.ini             # game=RS9E8P
    └── files/
        └── Image2.cvm/     # a folder, named after the archive
            └── B11_OPTION.ADX
```

- Each file in the folder takes the place of the file with the same name inside the archive (capitals don't matter). Only files the archive already has can be changed; new ones can't be added yet.
- The archive isn't copied (they are over a gigabyte): as the game starts, in memory, a file that fits in the room its original had is written there, and a bigger one goes at the end of the archive. The archive's index then points to it, and the sizes its header keeps are updated.
- If two mods change the same file, the one turned on last wins. A mod that replaces a whole `.cvm` (a file `files/Image2.cvm`) wins over the files other mods put inside it, which are left out.
- The log says how many went in: `mods: Image2.cvm: 2 file(s) inside it (1 in place, 1 at the end)`, and names any that couldn't, with the reason.
- In Netplay, they count like any mod's files.

### Texture packs

A texture pack changes how the game looks without touching its files: its custom textures take the place of the game's own as they are drawn. So it works the same in both games, whatever archive the original texture is in.

```text
Mods/
└── lime-menus/
    ├── mod.ini             # game=RS9E8P, as in any mod
    └── textures/
        └── tex1_256x256_12bdbb7524dd2461_9.png
```

- The textures are PNG or DDS files named as Dolphin dumps them (`tex1_<width>x<height>_..._<format>.png`), in any subfolders. A pack made for Dolphin works as it is: copy the files in its game folder (`Load/Textures/RS9E8P`, for example) into the mod's `textures` folder.
- It is turned on in **Mods & expansions** like any mod, where it is marked **Textures**. If two packs have the same texture, the one turned on last wins.
- When the game starts, the textures of the packs that are on are gathered in `Cache/textures`, in the user directory, as links to the packs' files, so they don't take space twice. The log says how many: `mods: textures: 49 from 1 mod(s)`.
- In Netplay, texture packs don't need to match: they only change what each player sees.
- With a large pack, the game can stutter a little the first time each texture appears, while it loads.

### Data patches

A `patches.ini` changes values inside the game's files as the game starts, such as an Extreme Gear's stats, without the mod carrying any of the game's files: only the values its author chose. As with every mod, nothing is written to your extracted game.

```ini
# A value in Sonic Riders' _Main.rel, and one in Zero Gravity's _MAIN.REL
# (inside the Image2.cvm archive)
_Main.rel@0x1000:f32 = 1.2
Image2.cvm/_MAIN.REL@0x2F940C:f32 += 80 km/h
```

- One change per line, `key = value`. Lines that start with `#` or `;` are comments.
- `+=` adds to the value the game has, and `*=` multiplies it: `_Main.rel@0x1000:f32 += 80 km/h`, `_Main.rel@0x1004:s32 *= 1.5`. They work on the value as the mods before have left it, so they can be combined.
- Speeds can be written in km/h (`300 km/h`): the games keep them as km/h divided by 216.
- **Any value in any file under `files`** (up to 64 MB: not a whole `.cvm`): `<file>@<place>:<type> = <value>`, for example `_Main.rel@0x1000:f32 = 1.2`. The types are `u8`, `u16`, `u32`, `s8`, `s16`, `s32` and `f32` (big-endian, as the consoles store them), and `bytes` (in hex: `3F 80 00 00`).
- **Any value in a file inside a `.cvm`** (Zero Gravity): the archive, then the file inside it, `<archive>.cvm/<file>@<place>:<type> = <value>`, for example `Image2.cvm/_MAIN.REL@0x2F940C:f32 += 80 km/h`. The changed copy of that file goes into the archive as a mod's file would (see [Files inside a .cvm](#files-inside-a-cvm)), so the log counts it there too. If a mod also puts that file in its `files/Image2.cvm/` folder, the changes are made on the mod's copy.
- If two mods change the same value, the one turned on last wins. If a mod also replaces that file, the changes are made on the mod's copy.
- With StaticRecomp, changes to a module's code (the code sections of a `.rel` file) are left out, since the recompiled module is the game's own code. Data is changed as with JIT64.
- When the game starts, the changed copies are made in `Cache/patched`, in the user directory, and the log says how many changes each mod made (`mods: my-mod: 3 data patch(es)`), and names any line that can't be used, with the reason.
- In Netplay, data patches count: everyone needs the same ones. The launcher marks these mods **Data patches**.

### Sounds

A mod whose code does something new (a drift, say) can bring its own sounds with a `sounds.ini` in its folder: a loop that plays while something lasts, faster at each level, and sounds that play once on numbered events. They are WAV files in the mod's folder (PCM, 16 bits, mono or stereo, any sample rate), mixed into the game's sound.

```ini
# Rows of four 32-bit words, one per controller port, that the mod's code writes
heartbeat = 0x80B7FB00     # goes up each frame the mod's code runs
loop_state = 0x80B7FB10    # 0 = the loop is off; N >= 1 = on, at level N - 1
event_count = 0x80B7FB20   # goes up by one for each event
event_id = 0x80B7FB30      # the last event's number
# A word that only holds this value while the mod's code is in memory
magic_address = 0x80B7FB40
magic_value = 0x534F4E44
loop = sounds/loop.wav
loop_volume = 0.6
loop_pitch_per_level = 0.06
event.1 = sounds/level1.wav
event_volume = 0.9
```

The mod's code (its data patches) writes those words; SR-Source reads them and plays the sounds. Nothing plays while the game is paused, when the heartbeat stops, or when the magic word doesn't hold its value. The full format is in ModernGekko's `src/runtime/mod_sounds_core.hpp`.

### Charge meter

The same way, a `hud.ini` draws a meter over the game: an arc that fills while the mod's code charges something, with a colour and a number for each level; it flashes at each new level and bursts when the charge is let go.

```ini
heartbeat = 0x80B7FB00   # as in sounds.ini
value = 0x80B7FB50       # how much is charged; 0 = not charging
step = 0x80B7F010        # the words with the value each level starts at
step = 0x80B7F014
step = 0x80B7F018
magic_address = 0x80B7FB40
magic_value = 0x534F4E44
port = 0                 # which controller's meter
x = 0.48                 # its centre, as fractions of the picture
y = 0.60
size = 0.10              # its radius, as a fraction of the picture's height
color = #19E6FF          # one per level
color = #FF2BD6
color = #FFE23B
```

The full format, with the events that make it burst, is in ModernGekko's `src/runtime/mod_hud_core.hpp`.

### Mods and Netplay

Every player needs the same mods on, in the same order, with the same files and data patches: Netplay checks them along with the game files. Texture packs are the exception: each player can have their own. When they differ, joining fails and the launcher says that the game, the mods or the recomp module don't match the host's. A mod's files are read the first time it is used in Netplay, and again when they change, so a large mod makes that lobby take a little longer to open.

### Code mods (`.mgm`)

ModernGekko can also load experimental code mod packages (`.mgm`) for the recompiled code, from the same `Mods` folders. They are always loaded (they have no box) and are listed apart on the **Mods & expansions** page. The `mod-template` folder of the ModernGekko fork shows how to build one.

---

## 🧩 Future Ecosystem & Expansion Plans

### 💽 Custom Story Expansions & Modding Support

One of the long-term ambitions of **Sonic Riders: Source** is to establish a modular ecosystem for custom content and community-created expansions.

The project aims to eventually support original story campaigns, additional characters, custom tracks, cutscenes and other fan-created content without requiring modifications to the original game assets.

The first step is in place: mods that replace or add the games' files when they start, without touching your copy (see [Mods](#-mods)). Story campaigns, characters and tracks need more than that, and are still planned.

Potential projects and concepts include:

- Custom story campaigns.
- Additional character slots.
- Original tracks and environments.
- Community-created expansions.
- Extended gameplay features.

<p align="left">
  <img src="docs/SR-Source Mods.png" alt="SR-Source x Custom Story" width="520">
</p>

<sub>This is a planned expansion concept and part of the project's long-term vision. Its implementation depends on future development of the required modding and expansion systems.</sub>

---

## 🤝 Contributing & FAQ

SR-Source is an experimental project, and contributions, technical feedback and testing reports are welcome.

Areas where help would be valuable include:

- C and C++ development.
- PowerPC and Wii system research.
- Static recompilation.
- Runtime development.
- Hardware compatibility testing.
- Documentation.

Whether you're interested in contributing code, testing the project or sharing technical knowledge, your help is appreciated.

Constructive feedback is always welcome. <3

### Does SR-Source currently support mods?
Yes: mods that replace or add the games' files, texture packs that change how they look, and data patches that change values such as an Extreme Gear's stats, without touching your copy. Put them in the `Mods` folder of the SR-Source user directory and turn them on in the launcher's **Mods & expansions** page (see [Mods](#-mods), which also says how to make one). In Zero Gravity, almost every file is inside one of three `.cvm` archives, and a mod can change files inside them too. ModernGekko can also load experimental code mod packages (`.mgm`). Bigger content, such as story campaigns, is still a future goal.

### Does SR-Source require Dolphin?
SR-Source currently uses a modified fork of **ModernGekko**, a Dolphin-derived runtime, to provide graphics, audio, input and Wii system services. You don't need to install Dolphin separately: the runtime is built from the `external/ModernGekko/` submodule. A more independent runtime is a long-term development goal.

### Is there a downloadable release?
Yes. From 0.1.0 on, the [Releases](https://github.com/KnivesDevilish/SR-Source/releases) page has a Linux build and an experimental Windows build (see [Downloading a Release](#-downloading-a-release)), and the launcher's **Check for updates** points to the newest one. You can also build SR-Source from source as described above.

### Does the project run at 60 FPS?
The game successfully ran from start to finish at 60 FPS during developer testing. This is an observed result from a specific test configuration, not a guarantee for every system.

### On Linux, a game closes as it starts with OpenGL ("The game process exited with code -11")
That is the graphics driver (Mesa) failing on a damaged entry of its shader cache, not the game. Delete that cache; the driver makes it again:

```bash
rm -rf ~/.cache/mesa_shader_cache ~/.cache/mesa_shader_cache_db
```

It only holds saved shaders: games that use OpenGL make theirs again, so their first start takes a little longer. Choosing **Vulkan** in **Settings** avoids it too.

### The Netplay lobby takes a long time to open
The first time, the lobby reads all of the game's files to check that every player has the same ones (several GB). From 0.2.1 the loading screen shows how far it has got; before, it stayed black and looked stuck. Let it finish once: the next times only the files that changed are read. If the launcher of an older release was closed meanwhile, end `moderngekko-run` in the Task Manager (Windows) or with `pkill -f moderngekko-run` (Linux) before trying again.

### Which versions of the games can I use?
The NTSC-U releases of Sonic Riders for GameCube (`GXEE8P`) and of Sonic Riders: Zero Gravity for Wii (`RS9E8P`). Other releases (PAL, Japanese) and the PS2, Xbox and PC versions have different executables and are outside the current project scope.

### Do both games run the same way?
Yes. Sonic Riders and Zero Gravity play through the same runtime, launcher and settings, and the downloads run both with ModernGekko's JIT64 CPU core. The experimental StaticRecomp mode, for those who build from source, has recompiled code for both; in Sonic Riders, most of the game's code still runs on the dynamic recompiler (see [Performance Notes](#performance-notes)).

### Is SR-Source made with AI?
Yes, together with its author, and openly: [How SR-Source is made](#-how-sr-source-is-made) says who does what.

### What happened to SR-ZGS?
It is the same project: SR-ZGS (Sonic Riders: Zero Gravity Source) became Sonic Riders: Source in 0.2.0, when the original Sonic Riders joined. See [Updating from SR-ZGS](#updating-from-sr-zgs-01x).

### Will Android be supported?
Android is a long-term target for the project. However, there is currently no supported Android build or verified mobile compatibility.

### Will custom story campaigns and fan content be supported?
Custom story campaigns, additional characters, tracks and other fan-created content are possibilities for future development. These features are not currently implemented.

### Are additional languages or voice localizations planned?
The launcher, its Netplay lobby and the patch notes are available in English, Spanish and Japanese. The game's own text and voices are those of your copy of the game. Additional text and audio localization options for the game may be explored in the future. No additional fan-dub integration is currently included in the working build.

### Do you plan to recompile other Sonic games?
SR-Source is focused on Sonic Riders and Sonic Riders: Zero Gravity. The project does not currently have plans to expand its scope to other Sonic titles.

---

## 🤖 How SR-Source is made

SR-Source is made by one person, KnivesDevilish, working with an AI model (Claude, by Anthropic). This is how, so everyone can decide knowing it:

- **What I do:** decide what SR-Source is and what goes into each version, design each feature and how it should feel (the launcher, Netplay, the mods, the drift for Zero Gravity), make the music and the artwork, play-test every change on my own PC before it goes in, bring the logs, memory snapshots and players' reports that each fix starts from, and publish the releases.
- **What the AI does:** writes most of the code with me, step by step, in the ModernGekko fork and in SR-Source; helps read the games' memory and code to find where they keep things (a gear's turn, a replay's inputs); and writes the tests that check each change.
- **How a change gets in:** in small steps. Each one is built, checked by automated tests, and played in the game; only then is it committed. Before a release, GitHub's machines build it for Linux and Windows and run the tests again.
- **What comes from others:** the recompiler (DolRecomp), the runtime (ModernGekko, with Dolphin's code) and the libraries, made by the people in the credits below.

The source code is all here to read. If a project made this way isn't for you, that is a fair choice too.

---

## ❤️‍🔥 Credits & Acknowledgments

**Created by** 奈依茲・悪魔的 (JP: Naizu Akumateki · EN: KnivesDevilish), with the SR-Source contributors and testers: research, development and testing. The launcher and Netplay lobby music are original tracks by KnivesDevilish, and the game selection screen's sounds were made for SR-Source.

**Built on:**

- **DolRecomp** — Static recompilation framework.
- **ModernGekko** by Hyperway — Runtime for GameCube/Wii recomps. SR-Source uses a modified fork of it.
- **RecompCore** — SpecialK / aharonahdoot.
- **Recomp template** — Literally God / MrPoloGit, who also added macOS support.
- **Dolphin** — The Dolphin Team and its contributors: the foundation for much of the runtime technology.
- **Invite codes** — The Dolphin project's public server (`stun.dolphin-emu.org`).
- **pl_mpeg** — Dominic Szablewski: the MPEG-1 decoder that plays the games' intros on the game selection screen.

**Licenses:**

| Component | License |
| --- | --- |
| SR-Source, ModernGekko | GNU GPL v3 |
| Dolphin | GNU GPL v2 or later |
| SDL 3 | zlib License |
| Dear ImGui, pl_mpeg | MIT License |
| Noto Sans CJK, Teko | SIL Open Font License 1.1 |

---

<p align="center">
  <img src="docs/SR-Source%20Artwork%20Dev.png" alt="Sonic Riders: Source Artwork" width="750">
</p>

This project is an independent fan project and is not affiliated with or endorsed by SEGA. Sonic Riders, Sonic Riders: Zero Gravity and their characters are trademarks of SEGA.
