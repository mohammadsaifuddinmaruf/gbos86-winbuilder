# gbOS86 Builder for macOS v0.1.2

macOS build of gbos86-winbuilder (based on upstream v0.1.2).

## Download

- `gbos86-winbuilder-macos-v0.1.2.zip` — `gbOS86 Builder.app`, universal binary (Intel x86_64 + Apple Silicon arm64).

## Install and run

1. Download the zip and unzip it. Move `gbOS86 Builder.app` to Applications (optional).
2. The app is ad-hoc signed and not notarized by Apple. On first launch, right-click the app and choose **Open**.
3. Click **Continue**. The app downloads the gbOS86 files and builds `gbOS86-<date>.img` in the folder shown in the app. You can change the output folder with **Change output & cache directory**.
4. The `overlay/` folder is bundled inside the app (`Contents/Resources/overlay`) and is applied automatically.

The output `.img` is the same bootable gbOS86 USB installer image that the Windows build makes. The build needs about 25 GB of free disk space and an internet connection.

## macOS changes from upstream

- Build script skips the Windows resource step on macOS; `winres` is now a Windows-only build dependency.
- Fonts fall back to system macOS fonts (SF Pro / SF Mono / Arial).
- "I need help" opens the issue tracker and "Open output folder" opens Finder with `open` instead of Windows tools.
- App bundle finds the bundled `overlay/` folder in `Contents/Resources/overlay`.
- Default output folder is the user's home folder when the app is started from Finder.
- File copies use a plain read/write stream. This fixes "Operation not permitted (os error 1)" when the output folder is on a macFUSE volume (for example, some external drives).
- Optional command line mode for testing: `gbOS86 Builder.app/Contents/MacOS/gbos86-winbuilder --headless <output-folder>` runs the same build pipeline and prints the log to the terminal.
- New `packaging/macos/` folder: app bundle script, `Info.plist`, icon generator and `.icns` icon.

## Checks done before publish

- Full build ran on macOS 26.6.1 (Intel x86_64) and passed: repo download, Google recovery download (7.44 GB), all payload downloads and SHA-256 checks, `super.img` packing (6 partitions, 3.79 GB) and `super.layout`, GPT + FAT32 image write.
- The final `gbOS86-20261225.img` (6,712,983,552 bytes) mounts read-only on macOS with an EFI partition (contains `EFI/BOOT/BOOTX64.EFI`) and a GBOS partition (contains `super.img`, `super.layout`, `busybox`, `hook.sh`, `patched/libhoudini.so`, `firmware/iwlwifi-Qu-c0-jf-b0-77.ucode`).
- Step 1 (repo extract + overlay) was tested on a macFUSE drive after the copy fix.
- The image was not booted on real gbOS86 hardware in this test.
