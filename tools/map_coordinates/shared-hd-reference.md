# Shared Auroa HD spatial reference

Use this protocol to exchange locations between the player, teammates and agents, even when agents have no live game access. It complements, not replaces, the game-world calibration in [README.md](README.md).

## Canonical reference

- Map ID: AUROA-HD-99cd5b07be5c
- Source: user-supplied SwissGameGuides assembled aurora-original.jpg, 60160 × 60160 pixels, SHA-256 99cd5b07be5c21ae431a4dd16538bd5719b79eebd760861ebc3fdcb78c39e111.
- Private package: Auroa-HD-Coordinate-Map.zip, SHA-256 2e572d6bdff11716ee3a3b6e2067c78b2f013cf83b9ff35cfbae1fc745c5c9e3. Seven levels, 1024-pixel tiles, native level 6. Keep the ZIP and extracted viewer privately; do not commit third-party imagery or private Drive URLs.
- Coordinates: normalized 0–1000, X right/east, Y down/south; both are source-image edge coordinates. Multiply each by 60.16 to obtain source pixels. A value of 1000 denotes the outer boundary, not an addressable pixel. Three decimal places are display precision, not gameplay accuracy. This is not latitude/longitude or native game meters.
- Earlier cropped maps use different frames. Never silently convert or accept those IDs.

## Player / agent workflow

Player opens the extracted index.html, clicks the location, copies the complete code and sends it with a brief observation. Agent can return another code for the player to paste into Go to Location. Use one code per point, two endpoints for a route, and multiple points for a search area. Do not infer an exact patrol location from a vague landmark name.

Agent with terminal access: run the resolver from the coordinate tools directory (Python 3.11+).

```powershell
cd tools/map_coordinates
```

```powershell
python hd_location.py "AUROA-HD-99cd5b07be5c X=450.000 Y=325.000"
```

This example resolves to image position (27072, 19552), not a verified encounter. For visual context, set $map to the known local ZIP path and $out to a new PNG path under the ignored private directory (or another private workspace). With Pillow already available:

```powershell
$code = "AUROA-HD-99cd5b07be5c X=450.000 Y=325.000"
```

```powershell
python hd_location.py $code --archive $map --output $out
```

The tool verifies the ZIP hash, reads only intersecting native tiles, marks the point, returns crop bounds, refuses an existing output and does not access game files. View the resulting image with the session's image inspection capability. Use --span 4096 for more context or 512 for a close view. Without archive access, an agent can still interpret coordinates and compare reports; ask for a private crop only when visual context is necessary. Never claim to see imagery from the numbers alone.

## Observation record

Example only (not a real sighting):

```json
{
  "id": "EXAMPLE-001",
  "location": "AUROA-HD-99cd5b07be5c X=450.000 Y=325.000",
  "kind": "foot_patrol",
  "mode": "Story",
  "observed_count": 3,
  "roles": ["rifleman", "rifleman", "breacher"],
  "position_quality": "estimated from map",
  "evidence": "PLAYER OBSERVED (illustrative only)",
  "formation_id": null
}
```

For actual tests also record timestamp/build, current mod package or archive hash, route endpoints if known, encounter behavior, and uncertainty. Keep raw reports/crops privately. Preserve useful sanitized observations in development notes under the existing repository rules. Map proximity alone does not prove a formation ID or world cell relationship.

## Verification

Exact script blob 7c0e10bdec35ce24bac4d1a81f8ee0fcd4e258cb verified against locally tested source. Tests passed for known conversion, boundary conversion, four invalid codes, four real 512-pixel crops (interior, two outer corners and tile boundary), wrong ZIP rejection and existing-output rejection. No game or live browser interaction tested in this pass. Independent review remains pending. World-meter calibration requires actual matched landmarks and separate verification; do not derive a distance in meters from normalized values.
