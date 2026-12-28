# Orbit Dashboard source

Wear OS watch face (Watch Face Format v2). There is no Java or Kotlin, and it is not a Gradle project.

## Screenshots
Preview renders with sample data from `render.py`, not photos of a watch.

| Ocean theme | Aurora theme |
|:---:|:---:|
| <img src="docs/screenshots/ocean.png" width="360" alt="Ocean theme"> | <img src="docs/screenshots/aurora.png" width="360" alt="Aurora theme"> |
| **Dim: all data** | **Dim: big clock** |
| <img src="docs/screenshots/dim_all.png" width="360" alt="Dim screen with all data"> | <img src="docs/screenshots/dim_clock.png" width="360" alt="Dim screen with big clock"> |

## Edit here
`gen.py` is the source. It writes `res/raw/watchface.xml` and `res/values/strings.xml`, so don't edit those two by hand.

## Setup (macOS or Linux; on Windows use WSL)
- Python 3, then `pip install -r requirements.txt`
- Cairo library (macOS: `brew install cairo`; Ubuntu: `sudo apt install libcairo2`)
- Inter and DejaVu fonts installed, so previews and icons look right (Inter files are in `res/font`)
- JDK, and the Android SDK with build-tools and platform android-35
- `export ANDROID_HOME=/path/to/Android/sdk`

## Commands
| Task | Command |
|---|---|
| Build the APK | `./build.sh` |
| Preview | `python3 render.py preview.png place=dallas` (add `--ambient` for dim) |
| Validate | `git clone https://github.com/google/watchface` once, then `python3 check.py` |
| Install on watch | `adb install -r out/OrbitDashboard.apk` |
| Play bundle | `python3 make_store.py`, then sign with `store/sign.sh` |

To sign the bundle, copy `store/sign.sh` next to the `.aab` in `store/work/out` and run it there.

## Releasing
Raise `versionCode` and `versionName` in `AndroidManifest.xml` (hand-installed) and `store/AndroidManifest.xml` (Play).

## Keys
`sign.jks` (password in `.keypass`, or set `KS_PASS`) signs the hand-installed APK, so updates install over your current copy.
Keep both private and back them up; `.gitignore` excludes them. Use a separate upload key for Play (`store/sign.sh` creates one).

## Also here
- `SPEC.md`: what the face does and its platform limits
- `store/`: listing text, privacy policy, submission steps, `assets.py` for icon and feature graphic
- `render.py` is an approximate previewer, not the watch's renderer
