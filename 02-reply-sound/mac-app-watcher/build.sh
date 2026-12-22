#!/bin/bash
# Builds "Claude Watcher.app" into ~/Applications.
set -e
cd "$(dirname "$0")"
APP="$HOME/Applications/Claude Watcher.app"
mkdir -p "$APP/Contents/MacOS"
swiftc -O main.swift -o "$APP/Contents/MacOS/watcher"
cat > "$APP/Contents/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0"><dict>
<key>CFBundleIdentifier</key><string>local.claude-watcher</string>
<key>CFBundleName</key><string>Claude Watcher</string>
<key>CFBundleExecutable</key><string>watcher</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>LSUIElement</key><true/>
</dict></plist>
PLIST
codesign --force --sign - "$APP"
echo built
