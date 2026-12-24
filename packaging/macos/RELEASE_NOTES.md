# gbOS86 Builder for macOS v0.1.2

First macOS build of gbos86-winbuilder (based on upstream v0.1.2).

## Download

- `gbos86-winbuilder-macos-v0.1.2.zip` — `gbOS86 Builder.app`, universal binary (Intel x86_64 + Apple Silicon arm64).

## Install and run

1. Download the zip and unzip it. Move `gbOS86 Builder.app` to Applications (optional).
2. The app is ad-hoc signed and not notarized by Apple. On first launch, right-click the app and choose **Open**.
3. Click **Continue**. The app downloads the gbOS86 files and builds `gbOS86-<date>.img` in the folder shown in the app. You can change the output folder with **Change output & cache directory**.
4. The `overlay/` folder is bundled inside the app (`Contents/Resources/overlay`) and is applied automatically.

The output `.img` is the same bootable gbOS86 USB installer image that the Windows build makes. The build needs 15–25 GB of free disk space and an internet connection.

## macOS changes from upstream

- Build script skips the Windows resource step on macOS; `winres` is now a Windows-only build dependency.
- Fonts fall back to system macOS fonts (SF Pro / SF Mono / Arial).
- "I need help" opens the issue tracker and "Open output folder" opens Finder with `open` instead of Windows tools.
- App bundle finds the bundled `overlay/` folder in `Contents/Resources/overlay`.
- Default output folder is the user's home folder when the app is started from Finder.
- New `packaging/macos/` folder: app bundle script, `Info.plist`, icon generator and `.icns` icon.

## Checks done before publish

- Built a release binary for x86_64-apple-darwin and aarch64-apple-darwin and combined them with `lipo`.
- The app binary starts and stays open on the build machine (macOS 26.6.1, Intel x86_64).
- The full image build (downloading 7.7 GB recovery and writing the image) was not run here.
