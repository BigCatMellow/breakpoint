# Player–agent map exchange

The HD map is our common spatial reference, independent of game installation, screen size or zoom. See [canonical identity and crop tool](shared-hd-reference.md) and [native tacmap work](README.md).

## Quick workflow

Open the built viewer alongside the existing tiles folder. Search named references or enter a full coordinate code. Click a point, enter the task, build/mod revision and mode, and use Copy agent brief. This includes the nearest three bivouacs, nearest three sites and nearest five overall references, regardless of map layer visibility; bearing is the selected point relative to each reference. Draft notes and the latest five saved observations are identified separately. For a complete handoff, Export session includes all waypoints, registered landmarks, sightings, selected point, route-loop flag and context. Merge session accepts only the same map ID and schema version, validates before mutation, appends new observations and skips conflicts without overwriting existing data. Existing route order, mode and loop setting are preserved on merge; incoming context is not automatically applied except empty task/build fields. Session JSON is a snapshot, not a live shared database. Keep observation records private unless explicitly authorized to publish sanitized findings.

## Build and distribution

The repository is public. Original viewer/template, exchange code and agent query tools are versioned here. Keep map imagery, source scripts, third-party reference extracts and local reports in ignored private storage. The separately delivered private toolkit contains viewer-data.json (SHA-256 94d2ae5b750e4dc17dd020a44d4012f2fa3277b70b6bb47b56ef72ff48570a4a), the complete 2,852-marker index, world reference index, named bivouacs, name crosswalk and a ready-to-use HTML file. The built HTML embeds derived data, so it is intentionally not committed. No third-party code or account configuration is needed to run the original viewer.

Run from tools/map_coordinates, with the private data path and a new output filename:

```powershell
python build_viewer.py $data $output
```

The output is a single offline HTML file. Copy it as index.html alongside the existing HD tiles folder after backing up saved data. Do not open the template as a finished map.

## Agent commands

Set $index to the private world reference JSON. The commands are read-only:

```powershell
python query_world.py $index search "Thumb Cove"
```

```powershell
python query_world.py $index --group bivouac --limit 3 near 460.385 261.691
```

The first returns source ID BI_19 and the canonical coordinate (460.385, 261.691). Use source ID, full map ID and position when names repeat. The second ranks nearest bivouacs and reports grid distance and bearing from each reference. Use the complete marker index for other layers. Do not interpret source drone/Wolf locations as live patrol tracks, or proximity as an internal formation identity. Use hd_location.py and the private tile ZIP for visual context.

## Evidence and limitations

The 98 named bivouacs preserve screenshot-derived positions. Other world markers are affine-aligned estimates from the 2019 SwissGameGuides source. Held-out check on 20 bivouacs: maximum 0.2083 grid units, not a guaranteed global error bound. Source extent 30,000 square is not verified as game-world meters. Polygon and polyline arrays are empty. Do not draw invented province borders; province labels are source metadata and may be incomplete.

Browser tests in isolated Chromium with injected storage verified existing 98+926 reference rows, session export, same-session idempotence, additive merge, map mismatch rejection and count rejection; the rebuilt viewer passed the same checks. CLI checked actual 1,024-row index, exact-name lookup, zero distance, bearing and invalid bounds. All four code blob SHAs matched locally tested files. Local file navigation/storage and independent review remain pending. No game installation or runtime modification.

Next: use this workflow to capture actual patrol observations, then match known landmarks to extracted game coordinates for meter calibration. Do not delay practical reporting for that calibration.
