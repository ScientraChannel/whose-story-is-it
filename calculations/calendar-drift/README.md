# How far did the calendars and the December stars move?

**Purpose.** Test two ideas: that old festival dates differ from ours because calendars moved, and that Orion's Belt and Sirius mark December 25 in particular.

**Requirements and run.** Python 3, standard library only. `python3 drift.py > results.txt` (under a second). Self-contained.

**Method.** Sun position, seasons, calendar conversion and precession follow Meeus, *Astronomical Algorithms*. Old dates are Julian, projected backwards before 45 BC. Fixed anchors: 1 Thoth 747 BC = February 26, and 1 Farvardin of Yazdegerd III = June 16, 632. Star tests use latitude 31.7 N, a flat horizon, no refraction and no dimming near the horizon. The time difference between atomic and Earth time is ignored, so ancient dates can be off by about a day.

**Results**
| Question | Result |
|---|---|
| Real winter solstice, in the calendar then used | Dec 23 (45 BC), Dec 21 (274), Dec 20 (354), Dec 15 (1079), Dec 12 (1582) |
| Julian December 25 in our calendar | Dec 23 (AD 1), Dec 26 (354), Jan 7 (2026) |
| Persian New Year without leap days | June 16 (632), about Mar 15 (1006, on the equinox), Feb 25 (1079, 18 days early) |
| 13 Farvardin, 2020 to 2031 | April 2 in eight years, April 1 in four |
| Birthday of Horus the Elder (365-day Egyptian year) | Moves through every season. Near the winter solstice around 519 BC, in late August by 26 BC |
| Sirius highest at midnight | 10 days before the solstice (4 BC), 6 before (354), 10 after (2026) |
| Belt and Sirius line meets the sunrise point | Within 0.1 degree on tested nights from 40 days before to 4 days after the solstice in 4 BC, if the hour may be chosen |
| Sirius at that sunrise | Already set, 31 degrees below the horizon in 4 BC |

**Conclusion.** Calendar drift is real and explains gaps of days or weeks. It cannot move one agreed date by eight months within a leap-year calendar. A drifting 365-day calendar passes through every season, so a match at one moment proves nothing alone. The star line works on many winter nights and does not single out December 25.
