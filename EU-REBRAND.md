# uav-core-eu

EU rebrand of [ArduPilot/ardupilot](https://github.com/ArduPilot/ardupilot),
forked 2026-12-23.

## Licence

ArduPilot is GNU GPL v3.0. This fork stays open and public. `COPYING.txt` is kept
unchanged and the copyright of the ArduPilot contributors stays with them. The
EU additions below are released under the same GPL-3.0.

## What this fork adds

`eu/verify.py` holds mission checks before a flight in the EU: geofence radius
by haversine distance, endurance from battery capacity and current draw, and the
120 m open category ceiling.

```bash
python3 eu/verify.py
```

Result on 2026-12-23: 4 tests, all pass.

## Upstream

All credit for the autopilot goes to the ArduPilot project and its contributors.
