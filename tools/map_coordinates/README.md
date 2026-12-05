# Tacmap coordinate readout

The intended UI is a small coordinate readout over the in-game tacmap. It
should show the grid position under the map cursor and follow pan and zoom.
Keep it separate from the Wolf patrol mod.

The tacmap readout is the current development priority. Patrol testing needs
repeatable coordinates that can identify an observed patrol's location and
be compared with world data. Start with a real Cape North capture, match
four visible bivouacs to extracted portal positions, and verify the fit
before using it for sightings. The first readout reports the Auroa grid in
meters. Latitude and longitude in degrees need a defined projection so
that reported points can be converted back to the same game positions.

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

## Fixed-view Windows overlay prototype

The prototype draws an external, click-through coordinate readout over a
calibrated windowed or borderless tacmap. It checks the foreground game
process, client size, cursor bounds and 16 sampled map colors. A failed
check hides the readout. Two consecutive matching samples are required
before showing it. Pixel matching is a heuristic, so use varied terrain
and verify the resulting view in-game. A new pan or zoom needs a separate
calibration. Continuous pan and zoom still need a verified read-only
source for the current cursor-to-world transform. A geographic degrees
display would also require a defined Auroa datum and projection.

Build locally using the existing Windows .NET Framework compiler. The
five-second delayed capture command only saves a new file if Breakpoint is the
foreground process immediately before and after capture. Keep all
captures and profiles under the ignored `private/` directory.

```powershell
$csc = "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
& $csc /nologo /warnaserror /target:exe /r:System.Drawing.dll /r:System.Windows.Forms.dll /r:System.Web.Extensions.dll /out:private\TacmapOverlay.exe tools\map_coordinates\TacmapOverlay.cs
& private\TacmapOverlay.exe --capture private\tacmap.png
```

Use an unscaled game client capture. Pick a rectangle of stable, varied map
terrain containing the four calibration landmarks. In the commands below,
replace `20 60 600 400` with that rectangle's left, top, width and height
in client pixels. Replace the sample calibration JSON with the measured
landmark correspondences for this capture.

```powershell
& private\TacmapOverlay.exe --fingerprint private\tacmap.png 20 60 600 400 |
    Set-Content -Encoding UTF8 private\tacmap-fingerprint.json
python tools\map_coordinates\calibration.py private\tacmap-measured-controls.json --overlay-config private\tacmap-fingerprint.json |
    Set-Content -Encoding UTF8 private\tacmap-profile.json
& private\TacmapOverlay.exe --verify-image private\tacmap-profile.json private\tacmap.png
```

After real landmark verification and review, run the overlay with
`private\TacmapOverlay.exe private\tacmap-profile.json`. Press
**Ctrl+Shift+F10** to close it. The utility uses screen pixels and window
geometry. It leaves game archives and mod settings untouched.

The prototype compiled on the gaming PC. A synthetic capture passed the
fingerprint, four-point calibration, profile validation and image-match
checks. An altered capture was rejected, and a capture attempt without
Breakpoint in the foreground wrote no file. A real tacmap capture with
verified landmark correspondences and an in-game visibility and input
check remain outstanding. Nothing was installed or launched over the game.

## Installed landmark candidates

On Windows, run the read-only landmark probe with the installed game
directory and a separately reviewed knowledgebase checkout. It uses the
same upstream reader and Oodle DLL as the patrol collector.

```powershell
python tools/map_coordinates/landmarks.py $game $kb --province N01
```

On Steam build 25349072 the probe found seven Cape North bivouac portals
that resolve to finite, rigid fast-travel transforms. The three values
for each portal are game-space X, Y and Z. Keep raw probe output private.
The fast-travel arrival point and the icon displayed on the tacmap still
need to be matched. Thumb Cove also has a separate intel record, so its
label cannot be treated as the bivouac icon's anchor. Verify landmark
identity and axis orientation before using these positions as calibration
controls.

## Auroa Agent Toolkit coordinates

The Toolkit identifies its map as `AUROA-HD-99cd5b07be5c`. Its coordinates
run from 0 to 1000 on each axis, with X increasing east and Y increasing
south. These are shareable map-image positions.

Save a JSON object mapping three named bivouacs to their center pixels in
one screenshot. Run the converter with the Toolkit's local bivouac index,
the controls file, and the sighting pixel.

```powershell
python tools/map_coordinates/toolkit_coordinates.py $catalog $controls $x $y
```

Twin Islands (labeled Twins Islands in-game and in the Toolkit), Typhoon
Bay, and Chalky Inlet were visible together at 4×. The converter produced
Toolkit X=426.511 Y=292.823 for the cursor in the first capture and
reproduced the catalog coordinate at the Typhoon Bay control. Use fresh
pixel controls after pan or zoom. Independent landmark verification and
in-game overlay integration remain pending.

### Toolkit overlay profile

Generate a fingerprint for an unscaled screenshot, then pass it to the
Toolkit converter. The Toolkit profile keeps the existing fixed-view
fingerprint checks and displays provisional X/Y coordinates. Meter
profiles retain their existing readout.

```powershell
& $overlay --fingerprint $screenshot 400 225 1000 770 |
    Set-Content -Encoding UTF8 $fingerprint
python tools/map_coordinates/toolkit_coordinates.py $catalog $controls --overlay-config $fingerprint |
    Set-Content -Encoding UTF8 $profile
& $overlay --verify-image $profile $screenshot
& $overlay $profile
```

The rectangle above was used for the first 2560×1440, 4× screenshot. For
another capture select a rectangle with varied terrain that contains the
three controls. The first profile reproduced X 426.511 / Y 292.823 for
the screenshot cursor and rejected a panned capture. Live visibility,
independent location accuracy, and tracking pan and zoom remain to be
verified or implemented.

### Live visibility finding

The overlay saw the foreground game and could capture its client. Two
captures labeled 4× showed different landmark positions and spacing. The
fixed-view profile rejected the changed view as designed. A new profile
verified against the second screenshot also failed to match the live
view after launch. This leaves live display unverified. Track landmark
position and scale in the live client, and verify a separate landmark
before using the display for patrol locations.

The player reported close and far views both labeled 4×. Across three
captures with that label, the same Twins Islands–Typhoon Bay pin pair
measured approximately 610, 632, and 646 pixels apart. The other two
pairs changed by similar proportions. Use the measured landmark spacing
to estimate scale; the zoom label alone cannot select a calibration.
