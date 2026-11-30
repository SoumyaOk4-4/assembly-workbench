<p align="center">
  <img src="assets/app-icon.png" alt="Assembly Workbench dragon logo" width="144">
</p>

<h1 align="center">Assembly Workbench</h1>

<p align="center">
  A lightweight desktop workbench for writing, building, running, and debugging
  Linux assembly.
</p>

<p align="center">
  <a href="https://github.com/SoumyaOk4-4/assembly-workbench/releases/latest">
    <img alt="Latest release" src="https://img.shields.io/github/v/release/SoumyaOk4-4/assembly-workbench?display_name=tag&color=35d985">
  </a>
  <a href="https://github.com/SoumyaOk4-4/assembly-workbench/actions/workflows/publish-release.yml">
    <img alt="Release workflow" src="https://img.shields.io/github/actions/workflow/status/SoumyaOk4-4/assembly-workbench/publish-release.yml?branch=main&label=release%20workflow">
  </a>
  <a href="LICENSE">
    <img alt="MIT License" src="https://img.shields.io/github/license/SoumyaOk4-4/assembly-workbench">
  </a>
</p>

---

## What it does

- **Edit** assembly in a syntax-highlighted editor with line numbers,
  auto-indent, find and replace, and comment toggling.
- **Build and run** programs for AArch64, ARM 32-bit, x86, and x86_64 using
  GNU assemblers/linkers and QEMU.
- **Debug** with GDB: step or continue, pause execution, set source or symbol
  breakpoints, inspect registers, memory, stack words, and disassembly, or enter
  GDB commands in the built-in console.
- **Customize** the editor with Light, Dark, Yellow, and Pink themes, plus
  adjustable fonts and tab width.
- **Use the Terminal** to run shell commands in the workbench, create multiple
  terminal sessions, and split them side-by-side or stacked.
- **Update** from the app with **Check Updates**.

## Get started

### Requirements

- Python 3 with Tkinter
- `gdb-multiarch`
- QEMU user-mode emulators (`qemu-user`)
- GNU assemblers and linkers: `binutils`, `binutils-aarch64-linux-gnu`, and
  `binutils-arm-linux-gnueabihf` for the targets you use
- Bash for the embedded Terminal tab

On Debian or Ubuntu, install the common dependencies with:

```sh
sudo apt install python3 python3-tk binutils binutils-aarch64-linux-gnu \
  binutils-arm-linux-gnueabihf gdb-multiarch qemu-user
```

For assembly that calls libc functions such as `printf`, also install the
matching GCC toolchain:

```sh
sudo apt install gcc-multilib gcc-aarch64-linux-gnu \
  gcc-arm-linux-gnueabihf
```

### Launch

Download and extract the [latest release](https://github.com/SoumyaOk4-4/assembly-workbench/releases/latest), then run:

```sh
./app
```

Open a source file directly:

```sh
./app path/to/program.s
```

You can also open a supported precompiled ELF executable (`AArch64`, `ARM
32-bit`, `x86`, or `x86_64`). The workbench detects its architecture and shows
static disassembly in the **Disassembly** tab. **Run** and **Build + Debug**
execute the selected binary under QEMU without rebuilding it. This provides
assembly-level inspection rather than Ghidra-style decompiled C.

The launcher starts the workbench in the background. On first launch, it opens
the bundled `template.s`; later launches restore your last source file and
preferences.

## Build, run, and debug

| Action | What it does |
| --- | --- |
| **Build** | Assembles and links the current source; diagnostics appear in Build. |
| **Run** | Builds and executes the program under QEMU. |
| **Build + Debug** | Starts QEMU and GDB for instruction-level debugging. |
| **Step** | Advances one machine instruction. |

**Continue** advances instructions under GDB/QEMU so **Pause** can stop after
the current instruction.

Select **Link with libc** before building to link the source through the
target's GCC driver with static libc. This supports standard library calls
without changing the existing system-call assembly build mode. For AArch64,
function arguments are passed in `x0`–`x7`; load each function's arguments
before its `bl` call, and preserve `x30` if `main` returns normally.

Click the editor gutter to toggle source breakpoints. While debugging, the
register panel shows values and condition flags; the Memory inspector reads
memory from a register, label, or address; and the Stack view shows 32
32-bit words from the current stack pointer.

Set the Memory inspector's **Bytes** value to read between 1 byte and 64 KiB;
the stack panel remains a focused 32-word view. Horizontal scrollbars keep
long source lines, register values, memory rows, and console output accessible.
When a range reaches unreadable memory, the inspector reports the number of
bytes GDB could actually read.

Use **Breakpoint…** to stop at a function, label, or address (for example
`main` or `*0x400800`). The **GDB Console** accepts standard single-line GDB
commands such as `info registers`, `break main`, `watch variable`, and
`x/16gx $sp`; console commands and their output remain visible in the tab.
Command history keeps the most recent 100 entries.

Supported targets are **AArch64**, **ARM 32-bit**, **x86 (32-bit)**, and
**x86_64**. Use assembly syntax and system calls appropriate to the selected
target.

Precompiled files must be little-endian ELF executables for one of those
targets. Static disassembly uses the corresponding GNU `objdump`; execution
uses the corresponding QEMU user-mode emulator. Disassembly has a 60-second
timeout that reports an error instead of silently truncating output.

## Editor and preferences

The editor includes syntax coloring, line numbers, auto-indent, configurable
tab spaces, comment/uncomment, go-to-line, find/replace, undo/redo, and
autosave. When closing with unsaved edits, you can save, discard, or cancel.

Choose **Settings** to select a theme, font, font size, and indentation width.
Preferences and recent files are stored in:

```text
$XDG_CONFIG_HOME/aarch64-assembly-workbench/settings.json
```

If `XDG_CONFIG_HOME` is not set, the default location is
`~/.config/aarch64-assembly-workbench/settings.json`.
The recent-file list keeps up to 10 entries.

### Terminal

Open the **Terminal** tab in the output panel to use the configured interactive
shell (Bash by default).
Use **New Terminal** to add a session, **Split Right** or **Split Down** to
choose the split direction, and **Close Terminal** to stop the active session.
ANSI styling is not rendered, and full-screen terminal applications that
require advanced cursor control are not supported. Scrollbars let you browse
terminal history and long output lines.

### Keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| Ctrl+S | Save |
| Ctrl+O | Open |
| Ctrl+N | New file |
| Ctrl+F | Find and replace |
| Ctrl+G | Go to line |
| Ctrl+/ | Comment or uncomment |
| Ctrl+Z / Ctrl+Y | Undo / redo |

## Updates and releases

Click **Check Updates** to look for the latest stable release. When one is
available, the app verifies and installs the updated program and icon, then
restarts. The download is limited to 2 MiB, and the app directory must be
writable.

To publish a release, update `APP_VERSION` in `app.py` and push a matching tag
(for example, `v1.0.2`). GitHub Actions creates the release with the ZIP
package as its only downloadable asset.

## License

Released under the [MIT License](LICENSE).
