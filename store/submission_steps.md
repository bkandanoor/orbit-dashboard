# Submit Orbit Dashboard to Google Play

Package name (permanent after upload): com.bharat.orbitface
Version 1.0 (version code 1). Target SDK 35.

## Which watches it works on
- Wear OS 5 or later (the face uses Watch Face Format 2). Play offers it only to these watches.
- Not supported: Wear OS 4 and earlier, Tizen Galaxy Watches (Galaxy Watch 3 and older), Apple Watch, Fitbit, Garmin and other non-Wear OS watches.
- Weather, world clock, health, stress and voice recorder taps point to Samsung apps. Expect them to do nothing on Pixel, OnePlus and other brands.
- Test on a non-Samsung Wear OS watch or emulator if you can; it has not been tested on any.

## Before you start
- A computer with a Java JDK (free from https://adoptium.net). A phone can't sign the bundle.
- A support email and a web page to host the privacy policy (for example Google Sites).
- Test on your watch: every tap, every Customize setting, both dim styles, both side rings and calories.

## 1. Sign the bundle
1. Unzip this kit on your computer and open a terminal in that folder.
2. Mac/Linux: `sh sign.sh`. Windows: run `sign.bat`.
3. Choose a password when asked. Answer the name questions.
4. You get OrbitDashboard-store.aab. Back up upload-key.jks and the password. Don't share them.

## 2. Developer account
1. Register at https://play.google.com/console (one-time USD 25) and verify your identity.
2. No payments profile is needed for a free app. Choose individual or business account carefully.

## 3. Privacy policy
Fill in the date and email in privacy_policy.md, publish it on a public page, and copy the link.

## 4. Create the app
1. Create app: Orbit Dashboard, English (US), App, **Free**. Once published as free, it can't be changed to paid.
2. Test and release > Advanced settings > Form factors: add **Wear OS**.

## 5. Store listing
- Text: store_listing.md
- App icon: icon_512.png
- Feature graphic: feature_1024x500.png
- Wear OS screenshots: the five files in screenshots/.
  They are preview renders with sample data. Replace them with real watch screenshots before review.

## 6. App content (suggested answers; confirm each is true for you)
| Question | Answer |
|---|---|
| Privacy policy | Your link |
| Ads | No |
| App access | All functionality available without login |
| Data safety | No data collected or shared |
| Content rating | Utility; no violence, user content or purchases inside the app |
| Target audience | 18 and over |
| Government / financial features | No / None |
| Health apps declaration | Declare activity and fitness; it shows heart rate, steps and any reading the wearer selects, and is not medical |

## 7. Price and countries
Leave the app free and pick countries.

## 8. Release
1. Upload OrbitDashboard-store.aab to a Wear OS test track and accept Play App Signing.
2. Personal account created after 13 November 2023: run a closed test with at least 12 testers,
   opted in for 14 days in a row, then apply for production access. Testers need Wear OS 5+ watches to try it.
3. Create the production release, add the release notes, and send for review.

## Updates and your own watch
- Each update needs a higher version code and the same upload key.
- Uninstall the copy you installed by hand before installing from Play (the signatures differ).
