# Tacmap coordinate readout

The intended UI is a small coordinate readout over the in-game tacmap. It
should show the grid position under the map cursor and follow pan and zoom.
Keep it separate from the Wolf patrol mod.

The offline calibration code converts pixels in one fixed map view to Auroa
eastings and northings. The three fit points must be noncollinear landmarks
with measured screen pixels and local grid positions in meters. A fourth
landmark checks the result against an explicit error limit.

```json
{
  "fit": [
    {"screen": [100, 100], "grid": [1000, 2000]},
    {"screen": [300, 100], "grid": [1400, 2000]},
    {"screen": [100, 300], "grid": [1000, 1600]}
  ],
  "check": {"screen": [300, 300], "grid": [1400, 1600]},
  "max_error_m": 0.1
}
```

These example numbers are synthetic. With that JSON saved as a local file,
run from the repository root:

```powershell
python tools/map_coordinates/calibration.py private/tacmap-calibration-fixture.json 200 150
```

The example returns 1200 m east and 1900 m north with zero check error.
An offline check also confirmed that a fourth point displaced by 10 m is
rejected. A map view calibrated this way becomes invalid when the game
pans, zooms, or changes the viewport.

A live overlay still needs a verified read-only source for the tacmap's
current cursor-to-world mapping, or for its transform and cursor position.
Verify it at real landmarks, including after pan and zoom, before drawing
coordinates over the game. The existing Tweaks waypoint and world-position
strings do not demonstrate an API. A geographic degrees display would
also require a defined Auroa datum and projection. No overlay is installed.
