# Orbit Dashboard: requirements

Derived from `../SPEC.md`, version 2.16 (version code 27). `SPEC.md` stays the source of truth.

## Change rules (from SPEC.md)
- Modify only the code required for the changed requirements.
- Never regenerate, reformat or refactor files unrelated to the requested spec change.

## Introduction
A free Wear OS watch face showing weather, time, activity, heart rate, shortcuts and two configurable rings.

## Constraints
| ID | Constraint |
|---|---|
| C1 | Watch Face Format v2, XML only, no app code |
| C2 | Wear OS 5 or later (API 34+); built for Galaxy Watch Ultra 2 |
| C3 | Canvas 1000 x 1000, round, black background |
| C4 | At most 8 complication slots and 20 settings. All are in use, so adding one means removing one |
| C5 | No heart rate history; the graph is decorative |
| C6 | No built-in calories, stress score or place name; these need a complication |
| C7 | The face cannot detect the watch brand |

## Requirements

### R1 Weather
*As a wearer, I want a 3-day forecast so I can plan my day.*
1. The face SHALL show day, icon, high and low for 3 days at the top.
2. IF weather is unavailable, THEN the face SHALL show "--".
3. WHEN the weather area is tapped, the face SHALL open Samsung Weather.

### R2 Date and time
1. The face SHALL show day, date, month (accent color) and year.
2. WHEN the date is tapped, the face SHALL open Calendar.
3. The clock SHALL follow the watch's 12/24-hour setting.
4. WHERE "Show seconds" is on, the clock SHALL show seconds in the accent color.

### R3 Sunrise, sunset and location
1. WHILE the location setting is Auto, the left of the clock SHALL show the next sunrise or sunset from slot 7.
2. IF slot 7 has no data on Auto, THEN the face SHALL show "SET CITY".
3. WHEN a city is chosen, the face SHALL show both times for that city in the watch's time zone, and a tap SHALL open Samsung Weather.
4. The setting SHALL offer Auto plus 50 cities in the US, Canada, India, Singapore and London.
5. The right of the clock SHALL show the watch's time zone and the location name from slot 6, else the chosen city, else "SET CITY".

### R4 Activity
1. The face SHALL show calories, steps (center) and step goal percentage.
2. Calories SHALL come from slot 1 and show "--" until a source supplies them.
3. WHEN one of these columns is tapped, the face SHALL open Samsung Health.

### R5 Heart rate
1. The face SHALL show a heart icon, a gray graph with a live dot, and the BPM.
2. The heart icon and live dot SHALL be colored by `round([HEART_RATE])`:

| Reading | Color |
|---|---|
| None | Gray, shows "--" |
| 1-59 | Blue `#38BDF8` |
| 60-99 | Green `#34D399` |
| 100-139 | Yellow `#FBBF24` |
| 140+ | Red `#EF4444` |
| Color rule fails | Gray with the number |

3. The graph and "BPM" SHALL stay gray (`#94A3B8`).
4. WHEN the heart row is tapped, the face SHALL open heart rate.

### R6 Buttons
1. The face SHALL show two side buttons and three round bottom buttons.
2. Left side button options: Maps (default), Phone, Messages, Alarm, Settings.
3. Right side button options: Home (default), Phone, Messages, Alarm, Settings.
4. Bottom button options: Record, Spotify, Battery, WhatsApp, Messages, Phone, Alarm, Calendar, Maps, Home, Settings. Defaults: Record, Spotify, Battery.
5. WHEN a complication is chosen for a bottom button, it SHALL replace the button and its app setting SHALL have no effect.

### R7 World clock and notifications
1. The bottom left SHALL show a globe, city and time. Cities: Chennai (default), Dubai, Singapore, Tokyo, UTC.
2. WHEN tapped, it SHALL open Samsung World Clock.
3. The bottom right SHALL show a label, chat icon and unread count, and a tap SHALL open WhatsApp. *(See open issue O1.)*

### R8 Side rings
1. Each ring SHALL have 8 segments and a curved label that follows the selected data (title and/or value; icon if that is all there is).
2. The left ring SHALL default to battery: 2 red, 1 accent and 5 green segments filled by level. Other data SHALL fill green. A tap SHALL open Battery.
3. The right ring SHALL fill in the accent color, show "SELECT DATA" when empty, and open Samsung Stress when tapped.
4. WHERE "Stress words and colors" is on (default off) AND the data is ranged, the ring SHALL show by quarter: RELAXED green, NORMAL yellow, MEDIUM orange, HIGH red.
5. The stress label SHALL be the data's title and level, or the level alone if untitled.
6. Goal data SHALL keep its normal label and the accent color.
7. Known limit: Samsung's stress complication appears to send no score to third-party faces.

### R9 Personalization
1. Color themes (main / accent):

| Theme | Main | Accent |
|---|---|---|
| Ocean (default) | `#22D3EE` | `#FBBF24` |
| Aurora | `#34D399` | `#A78BFA` |
| Sunset | `#FB923C` | `#FB7185` |
| Ice | `#E2E8F0` | `#60A5FA` |
| Ruby | `#EF4444` | `#FBBF24` |
| Lime | `#A3E635` | `#22D3EE` |

2. Clock font: Bold (default), Light, Serif, Mono.
3. Clock color: White (default), Theme main, Theme accent.
4. "Show labels" (default on) SHALL hide optional labels when off; ring, calorie, step and goal labels stay on.

### R10 Dim (always-on) screen
1. "Big clock" (default) SHALL show a large thin time, date, current weather, steps and goal %, heart rate and battery.
2. "All data" SHALL show the full layout with a thin clock.
3. WHILE "All data" is active, each section SHALL follow its switch: Date, Weather, Activity, Heart, Buttons, Extras (all default Show).
4. Lit pixels SHALL stay under 15%.

### R11 Store version
1. Labels SHALL read MUSIC (not SPOTIFY), CHAT (not WHATSAPP) and "Smart home" (not "Google Home"). Tap targets are unchanged.
2. It SHALL target SDK 35 (hand-installed copy: 34), version 1.0, code 1.
3. It SHALL be free on Google Play. Package: `com.bharat.orbitface`.

### R12 Release quality
1. The schema check SHALL report 0 errors.
2. The APK signature check SHALL pass.
3. On the watch: 68 bpm is green, every tap opens the expected app, every setting does what it says, both dim styles look right, and bottom icons are clear of the edge.

## Open issues found during conversion
| ID | Issue |
|---|---|
| O1 | SPEC.md section 3 says the bottom right label is "Messages". The code shows "WHATSAPP" (store: "CHAT"), and the count covers all unread notifications |
| O2 | `store/privacy_policy.md` says purchases are processed by Google Play, but the app is free |
