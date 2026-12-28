#!/bin/sh
# Mac/Linux. Needs a JDK (keytool, jarsigner). You choose the password when asked.
set -e
[ -f upload-key.jks ] || keytool -genkeypair -keystore upload-key.jks -alias upload -keyalg RSA -keysize 2048 -validity 10000
jarsigner -keystore upload-key.jks -sigalg SHA256withRSA -digestalg SHA-256 -signedjar OrbitDashboard-store.aab OrbitDashboard-store-unsigned.aab upload
echo "Upload OrbitDashboard-store.aab. Keep upload-key.jks and its password safe."
