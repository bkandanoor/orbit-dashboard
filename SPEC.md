# RULES 
When updating an existing feature from SPEC.md, modify only the code required for the changed requirements; never refactor or regenerate unrelated files
Never regenerate, reformat, or refactor existing files unrelated to the requested spec delta.

# Orbit Dashboard: watch face specification

Describes version **2.16** (version code 27) as built. Edit this file to request changes, and use section 12 to list them.

## 1. Product
| Item | Value |
|---|---|
| Type | Wear OS watch face, Watch Face Format (WFF) v2, XML only, no app code |
| Package | `com.bharat.orbitface` |
| Watches | Wear OS 5 or later (API 34+). Built for Galaxy Watch Ultra 2 |
| Canvas | 1000 x 1000, round, black background |
| Price | Free on Google Play |

## 2. Platform limits (any change must fit these)
- At most 8 complication slots and 20 user settings. **All are in use.** Adding one means removing one.
- No heart rate history. Only the current reading is available, so the graph is decorative.
- No built-in calories, stress score or place name. Calories and stress need a complication that supplies them.
- A face cannot tell which watch brand it is on.

## 3. Layout (top to bottom)
| Area | Content | Tap |
|---|---|---|
| Top | 3-day weather: day, icon, high, low. "--" when unavailable | Samsung Weather |
| Arc | Theme main color | |
| Date | Day, date and month (accent), year. y 268 | Calendar |
| Clock | 12/24h follows the watch. Optional seconds in accent color | |
| Left of clock | Location setting on Auto: next sunrise or sunset from slot 7. City chosen: both times for that city, shown in the watch's time zone. "SET CITY" on Auto when slot 7 has no data | Samsung Weather when a city is chosen |
| Right of clock | Location name from slot 6 (else the chosen sunrise/sunset city, or "SET CITY" on Auto) and the watch's time zone | |
| Sides, middle | Left side button (112,500), right side button (888,500) | Chosen app |
| Columns | Calories, Steps (center), Step goal % | Samsung Health |
| Heart row | Heart icon, gray graph with live dot, BPM | Heart rate |
| Buttons | Three round buttons, centers y 736 / 744 / 736 | Chosen app |
| Lower arc | Theme main color | |
| Bottom left | World clock city and time, globe icon | Samsung World Clock |
| Bottom right | Messages label and unread count, chat icon | WhatsApp |
| Left ring | 8 segments, curved label. Battery by default | Battery |
| Right ring | 8 segments, curved label. "SELECT DATA" when empty | Samsung Stress |

## 4. Heart rate colors
Apply to the heart icon and live dot only. Graph and "BPM" stay gray (`#94A3B8`).

| Reading | Color |
|---|---|
| None | Gray, shows "--" |
| 1-59 | Blue `#38BDF8` |
| 60-99 | Green `#34D399` |
| 100-139 | Yellow `#FBBF24` |
| 140+ | Red `#EF4444` |
| Color rule fails | Gray with the number |

The rule uses `round([HEART_RATE])`. This fix for "red at 68" is **not yet verified on a watch**.

## 5. Side rings
- **Label:** follows the selected data (title and/or value; icon if that is all there is).
- **Left:** battery shows 2 red, 1 accent and 5 green segments, filled by level. Other data fills green.
- **Right:** fills in accent color. With "Stress words and colors" on (off by default), ranged data shows by quarter: RELAXED green, NORMAL yellow, MEDIUM orange, HIGH red. The label is the data's title and the level, or the level alone if it has no title. Goal data keeps its normal label and accent color.
- **Known limit:** Samsung's stress complication appears to send no score to third-party faces.

## 6. Complication slots
| ID | Name | Default | Accepts |
|---|---|---|---|
| 1 | Calories | "--" | Short text, ranged value |
| 7 | Sunrise and sunset | Built-in sunrise/sunset source | Short text |
| 3 | Bottom left button | Record | Short text, icon, image |
| 4 | Bottom middle button | Spotify | Short text, icon, image |
| 5 | Bottom right button | Battery | Short text, icon, image |
| 6 | Location name | Chosen sunrise/sunset city | Long text, short text |
| 9 | Right ring | Select data | Ranged, goal, short text, icon, image |
| 10 | Left ring | Battery | Ranged, goal, short text, icon, image |

For slots 3, 4 and 5 the default is the app chosen in Settings. Choosing a complication replaces that button, and its app setting then has no effect.

## 7. Settings (20)
| Setting | Options (default first) |
|---|---|
| Color theme | Ocean, Aurora, Sunset, Ice, Ruby, Lime |
| Clock font | Bold, Light, Serif, Mono |
| Clock color | White, Theme main, Theme accent |
| Show seconds | On, Off |
| Show labels | On, Off (ring, calorie, step and goal labels stay on) |
| Stress words and colors | Off, On |
| Dim screen style | Big clock, All data |
| Dim switches (6) | Date, Weather, Activity, Heart, Buttons, Extras: all Show |
| Left side button | Maps, Phone, Messages, Alarm, Settings |
| Right side button | Home, Phone, Messages, Alarm, Settings |
| Bottom left app, Bottom middle app, Bottom right app | Record, Spotify, Battery, WhatsApp, Messages, Phone, Alarm, Calendar, Maps, Home, Settings |
| World clock city | Chennai, Dubai, Singapore, Tokyo, UTC |
| Sunrise/sunset location | Auto (watch location), then 50 cities in the US, Canada, India, Singapore and London |

## 8. Themes (main / accent)
| Theme | Main | Accent |
|---|---|---|
| Ocean | `#22D3EE` | `#FBBF24` |
| Aurora | `#34D399` | `#A78BFA` |
| Sunset | `#FB923C` | `#FB7185` |
| Ice | `#E2E8F0` | `#60A5FA` |
| Ruby | `#EF4444` | `#FBBF24` |
| Lime | `#A3E635` | `#22D3EE` |

## 9. Dim (always-on) screen
- **Big clock:** large thin time, date, current weather, steps and goal %, heart rate and battery.
- **All data:** the full layout with a thin clock. Each section follows its dim switch.
- Keep lit pixels under 15%.

## 10. Store version differences
- Labels: MUSIC instead of SPOTIFY, CHAT instead of WHATSAPP, "Smart home" instead of "Google Home". Tap targets are unchanged.
- Target SDK 35 (hand-installed copy: 34). Version 1.0, version code 1.

## 11. Build and checks
| File | Purpose |
|---|---|
| `gen.py` | Source of truth. Generates `watchface.xml` and `strings.xml` |
| `check.py` | Validates against Google's WFF v2 schema |
| `render.py` | Preview images with sample data (not the real watch renderer) |
| `icons.py` | Pictures for the choices in the Customize screen |
| `build.sh` | Builds and signs the APK |
| `make_store.py` | Builds the unsigned store bundle. Run this one: it swaps the brand names (section 10), then runs `store/build_aab.py` |
| `store/build_aab.py` | Packaging step used by `make_store.py`. Does not work on its own |

Done for each release: schema check with 0 errors, APK signature check.

Not done: testing on a watch by the builder, `bundletool` check, memory footprint check, testing on non-Samsung watches.

Acceptance on the watch:
- [ ] Heart color matches the reading (68 is green)
- [ ] Every tap opens the expected app
- [ ] Every setting changes what it says
- [ ] Both dim styles look right
- [ ] Bottom icons are clear of the edge

## 12. Change requests
| # | Area (section) | Current | Wanted | Priority |
|---|---|---|---|---|
| 1 | Dim screen (9) | Big clock tested the raw heart rate | Test the rounded value, like the main screen. Done in 2.15, not yet verified on a watch | |
| 2 | Slots and settings (6, 7) | Side and bottom buttons had the same names in Customize | "Left side button", "Bottom left button" and so on. Done in 2.15, not yet verified on a watch | |
| 3 | Side rings (5) | Untitled data was labeled "STRESS", goal data got stress levels, and the setting's options read Hide / Show | Level word only, ranged data only, and Off / On. Done in 2.15, not yet verified on a watch | |
| 4 | Sunrise/sunset location (7) | 49 cities, without Singapore | Add Singapore. Done in 2.16, not yet verified on a watch | |
| 5 | | | | |
