#!/bin/bash
# Build a macOS .app bundle for gbos86-winbuilder.
# Usage: packaging/macos/package.sh
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
APP_NAME="gbOS86 Builder"
BIN_NAME="gbos86-winbuilder"
BIN="$ROOT/target/release/$BIN_NAME"
ARM_BIN="$ROOT/target/aarch64-apple-darwin/release/$BIN_NAME"
DIST="$ROOT/dist"
APP="$DIST/$APP_NAME.app"

if [ ! -f "$BIN" ]; then
  echo "Release binary not found at $BIN. Run: cargo build --release" >&2
  exit 1
fi

rm -rf "$APP"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources"

if [ -f "$ARM_BIN" ] && [ "$(uname -m)" = "x86_64" ]; then
  # Combine both architectures into one universal binary
  lipo -create "$BIN" "$ARM_BIN" -output "$APP/Contents/MacOS/$BIN_NAME"
else
  cp "$BIN" "$APP/Contents/MacOS/$BIN_NAME"
fi
chmod +x "$APP/Contents/MacOS/$BIN_NAME"
cp "$ROOT/packaging/macos/Info.plist" "$APP/Contents/Info.plist"

# Bundle overlay/ so the app finds its files from Contents/Resources/overlay
cp -R "$ROOT/overlay" "$APP/Contents/Resources/overlay"

# Bundle icon if present
if [ -f "$ROOT/assets/icon.icns" ]; then
  cp "$ROOT/assets/icon.icns" "$APP/Contents/Resources/icon.icns"
fi

# Ad-hoc sign so macOS Gatekeeper accepts the local bundle better
codesign --force --deep --sign - "$APP" >/dev/null 2>&1 || true

ZIP="$DIST/gbos86-winbuilder-macos-${1:-local}.zip"
rm -f "$ZIP"
( cd "$DIST" && ditto -c -k --keepParent "$APP_NAME.app" "$ZIP" )
echo "Created $ZIP"
