#!/usr/bin/env bash
# Builds and signs out/OrbitDashboard.apk (the copy you install by hand).
set -euo pipefail
cd "$(dirname "$0")"
if [ -n "${ANDROID_HOME:-}" ]; then
  BT=$(ls -d "$ANDROID_HOME"/build-tools/* | sort -V | tail -1); export PATH="$BT:$PATH"
fi
JAR="${ANDROID_JAR:-${ANDROID_HOME:?Set ANDROID_HOME to your Android SDK folder}/platforms/android-35/android.jar}"
python3 gen.py
python3 icons.py
python3 render.py res/drawable-nodpi/preview.png
rm -rf build && mkdir -p build out
aapt2 compile --dir res -o build/res.zip
aapt2 link -o build/unsigned.apk -I "$JAR" --manifest AndroidManifest.xml --min-sdk-version 34 --target-sdk-version 34 build/res.zip
zipalign -f 4 build/unsigned.apk build/aligned.apk
export KS_PASS="${KS_PASS:-$(cat .keypass)}"
apksigner sign --ks sign.jks --ks-pass env:KS_PASS --out out/OrbitDashboard.apk build/aligned.apk
apksigner verify out/OrbitDashboard.apk
echo "Built out/OrbitDashboard.apk"
