# Map coordinate workbench — browser fallback and in-game calibration

Primary deliverable remains the in-game tacmap cursor readout, ideally following pan and zoom. This workbench is a local screenshot-based tool, not an extension of the third-party interactive map. No game code, archives, third-party assets or installation changes.

## Use now

1. Save [workbench.html](workbench.html) locally and open it in a browser.
2. Capture an appropriate map view from your own game or the [SwissGameGuides map](https://swissgameguides.com/maps/ghost_recon_breakpoint/auroa/interactive_map.html), subject to its permissions. Load that image in the workbench. Nothing is uploaded.
3. Hover to see image pixels; click to select and copy a location. These are **image-relative**, not world meters. Share the same image privately with a teammate or local agent, verifying the SHA-256 when available; a filename alone does not establish identity. Browser zoom inside the workbench does not change original image pixel coordinates.
4. For calibrated coordinates, use three distinct widely spaced landmarks and a separate fourth check landmark. Enter verified E/N meters and an explicit error tolerance. Do not invent map axes or use portal arrival coordinates without checking correspondence to map icons. Values outside the fit triangle are marked extrapolated.

## In-game path (current priority)

Use the unscaled full game-client capture produced by the existing overlay capture command in [README](README.md), not a cropped screenshot or the website map. Run the existing landmark probe locally and resolve four Cape North landmark identities and game-space axes. Use this workbench to click the icon centers and export the JSON calibration controls under ignored private/. The existing calibration.py independently consumes that JSON; build a fingerprint and overlay profile using the documented commands. Review the real residual, landmark correspondence and region, then test the existing external click-through overlay in solo PvE. No live installation or process hook is authorized by this change.

A website screenshot can be calibrated separately to the same verified E/N landmarks, but its pixel transform must never be used as an in-game overlay transform. The website implementation was inaccessible in this session; no map API or tile projection is assumed. Continuous in-game pan/zoom still requires a verified transform source or view tracking; fixed-view overlay hides when the fingerprint changes.

## Verification and limits

Eight synthetic checks of the exact affine solver embedded in the HTML passed (known point, check residual, bounds/extrapolation, rejected bad fourth point, repeated/degenerate controls and origin). This is not browser UI or live-game verification. Browser smoke tests, independent review and actual landmark calibration remain required. No map image bundled.