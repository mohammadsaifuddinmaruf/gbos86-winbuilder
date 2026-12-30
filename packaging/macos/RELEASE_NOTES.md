# gbOS86 Builder for macOS v0.1.6

macOS build of gbos86-winbuilder (based on upstream v0.1.2).

## Download

- `gbos86-winbuilder-macos-v0.1.6.zip` — `gbOS86 Builder.app`, universal binary (Intel x86_64 + Apple Silicon arm64).

## Install and run

1. Download the zip and unzip it. Move `gbOS86 Builder.app` to Applications (optional).
2. The app is ad-hoc signed and not notarized by Apple. On first launch, right-click the app and choose **Open**.
3. Click **Continue**. The app downloads the gbOS86 files and builds `gbOS86-<date>.img` in the folder shown in the app. You can change the output folder with **Change output & cache directory**.
4. The `overlay/` folder is bundled inside the app (`Contents/Resources/overlay`) and is applied automatically.

The output `.img` is the same bootable gbOS86 USB installer image that the Windows build makes. The build needs about 25 GB of free disk space and an internet connection.

## Changes in this release

- Fix: the firmware archive was skipped during Step 4. `apply_custom_overlay()` creates `usb_stage/firmware` early, so the old `is_dir()` check always skipped the unpack and the SOF audio firmware images were missing. Step 4 now uses a `.fw_unpacked` marker and copies the custom Wi-Fi ucode again after the unpack.
- Update: `overlay/hook.sh` is now the current upstream `usb/hook.sh`, with the winbuilder bind-mount block for the patched `libhoudini.so` kept. This brings in newer upstream fixes, including audio mixer/audio_config setup for more laptops.
- Resume: the builder reuses the cached upstream repository and the cached USB stage from an earlier run.
- Progress: the app now shows messages for file copies into the FAT partition, with a percent line for large files.

## Checks done before publish

- `cargo build --release` passed for x86_64 and aarch64; the app bundle contains a universal binary.
- `overlay/hook.sh` passed `bash -n`.
- The full image build and boot on real hardware were not tested in this release check.
