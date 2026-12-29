# Orbit Dashboard: design

Version 2.16. Requirement IDs refer to `requirements.md`.

## Architecture
A declarative Watch Face Format v2 face. Python generates the XML; the watch renders it.

```
gen.py ──> res/raw/watchface.xml + res/values/strings.xml
icons.py ──> Customize screen pictures
render.py ──> preview images (approximation, not the watch renderer)
                 │
     build.sh ───┴──> out/OrbitDashboard.apk (signed with sign.jks)
     make_store.py ─> store/build_aab.py ─> unsigned .aab
     check.py ──> validates against Google's WFF v2 schema
```

## Components
| Component | Responsibility |
|---|---|
| `gen.py` | Source of truth for layout, settings, slots and strings |
| `icons.py` | Pictures for each Customize choice |
| `render.py` | Previews with sample data |
| `check.py` | Schema validation |
| `build.sh` | Compile, align, sign, verify |
| `make_store.py` | Copies the face, swaps brand names, then packages it |
| `store/build_aab.py` | Packaging step; does not run on its own |

Do not edit `watchface.xml` or `strings.xml` by hand.

## Layout
| Area | `gen.py` function | Requirement |
|---|---|---|
| Weather | `weather()`, `wicon()` | R1 |
| Date, time zone, arcs, steps | `scene()` | R2, R3, R4 |
| Clock | `clock()` | R2 |
| Sun times, city name | `sunrows()`, `sun_slot()`, `city_slot()`, `placecol()` | R3 |
| Calories, step goal | `calorie_slot()`, `scene()` | R4 |
| Heart row | `scene()` | R5 |
| Side and bottom buttons | `preset()`, `button()`, `circ_slot()` | R6 |
| World clock, unread count | `scene()` | R7 |
| Side rings | `ring_slot()`, `battery()`, `by_level()`, `stress_label()` | R8 |
| Settings | `cfg()` | R9, R10 |
| Dim screen | `ambient_layer()`, `full()` | R10 |

## Complication slots (8 of 8)
| ID | Name | Default | Accepts | Dim switch |
|---|---|---|---|---|
| 1 | Calories | "--" | Short text, ranged | Activity |
| 3 | Bottom left button | Record | Short text, icon, image | Buttons |
| 4 | Bottom middle button | Spotify | Short text, icon, image | Buttons |
| 5 | Bottom right button | Battery | Short text, icon, image | Buttons |
| 6 | Location name | Chosen city | Long text, short text | Date |
| 7 | Sunrise and sunset | Built-in source | Short text | Date |
| 9 | Right ring | Select data | Ranged, goal, short text, icon, image | Extras |
| 10 | Left ring | Battery | Ranged, goal, short text, icon, image | Heart |

## Settings (20 of 20)
| IDs | Count |
|---|---|
| `theme`, `font`, `clockColor`, `seconds`, `labels` | 5 |
| `stressWords`, `dimStyle` | 2 |
| `dimDate`, `dimWeather`, `dimActivity`, `dimHeart`, `dimButtons`, `dimExtras` | 6 |
| `leftApp`, `rightApp`, `btn1`, `btn2`, `btn3` | 5 |
| `city`, `place` | 2 |

## Key decisions
| Decision | Reason |
|---|---|
| `round([HEART_RATE])` in color rules | Some watches supply the reading as text (C7, R5) |
| Sun times calculated on the watch (NOAA approximation) for fixed cities | A face cannot read the weather location (R3) |
| Built-in sunrise/sunset source on Auto | Follows the watch's location (R3) |
| World clock limited to cities without daylight saving | Fixed offsets stay correct (R7) |
| City names over 10 characters shown as short codes | Fits the column (R3) |
| Separate store manifest and label swap | Avoids brand names on the store (R11) |

## Tap targets
| Area | Opens |
|---|---|
| Weather, chosen-city sun times | Samsung Weather |
| Date | Calendar |
| Calories, steps, goal | Samsung Health |
| Heart row | Heart rate |
| World clock | Samsung World Clock |
| Unread count | WhatsApp |
| Left ring / right ring | Battery / Samsung Stress |

Samsung targets may do nothing on other brands.

## Error handling
| Case | Behavior |
|---|---|
| No weather | "--" |
| No calories source | "--" |
| No heart reading | Gray "--" |
| Empty right ring | "SELECT DATA" |
| No sun data on Auto | "SET CITY" |

## Testing
Schema check and signature check run at build time. Not done: testing on a watch by the builder, `bundletool` check, memory footprint check, non-Samsung testing.
