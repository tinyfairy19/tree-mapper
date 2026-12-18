# Tree Mapper

> A mobile offline tool for field tree data viewing, verification, and editing.

[**简体中文**](README_CN.md)

---

## Version

Current release: **v1.2**. See [Releases](https://github.com/tinyfairy19/tree-mapper/releases) for the full history.

### What's New in v1.2

1. **Custom fields** — Field definitions are now set only in the **CSV field-mapping dialog** (the ☰ menu entry has been removed). Text, number (with optional unit), date, single-select, and checkbox types are supported, with required, default value, ordering, table visibility, and enable/disable. A field can be mapped to a CSV column or created as a field that is not present in the CSV and filled in later from the tree editor. They appear in the edit panel, data table, and attribute display/filter, and are included in CSV import/export. Disabling or deleting a field keeps historical values on trees hidden.
2. **Base imagery** — ☰ → Base Imagery contains online tile imagery and a custom base image. The online part ships with Esri World Imagery (no API key) and also accepts a custom XYZ / WMTS tile URL. The custom part imports **TIF/TIFF, PNG, JPG, or WebP**. After import the image is selected in the current coordinate system; drag it into place on the map, pinch on the image to resize it, then tap **Fix position**. The image moves with trees when panning, zooming, or rotating, and its opacity, width, and rotation can be adjusted. **The CSV mapping dialog lets you specify the coordinate type (local X/Y or WGS84 longitude/latitude)**; only data marked as longitude/latitude can show online tiles.
3. **Built-in species field and clearer overlays** — `species` / 树种 is now a built-in default field, so it appears automatically in CSV mapping, the tree editor, data table, attribute display, and CSV export. Legacy custom fields named 树种/species are merged into the built-in field and their duplicate definitions are removed at startup. Over base imagery, tree markers now have a white outer outline and Tree ID, Real ID, attribute text, and boundary numbers have a white text outline for better legibility.
4. **GPS record mode and English UI** — GPS refreshes now update only the current position and track and no longer force the view back to the current location. A new **🎯 Locate** button centers on the current position on demand and keeps the current zoom level. English mode now covers latitude/longitude, accuracy, status, attribute-display labels, editor coordinate labels, mapping field labels, and related controls.
5. **Sample GPS data** — adds `sample_gps_lonlat.csv` (20 simulated WGS84 trees) for testing latitude/longitude import, online tiles, and custom base imagery.

### What's New in v1.1

1. **Refined display interface** — The bottom control bar is now grouped by purpose: view settings (rotation, DBH scale) and display settings (Tree ID / Real ID labels, the attribute shown next to each tree, and filtering) each sit on their own row, so related controls are easier to find and the screen stays uncluttered. In Record Mode, a status line at the bottom of the canvas shows the live GPS coordinates, accuracy, status, and refresh time, keeping the information you need while walking in sight.
2. **Scan to fill the tree-tag number** — The Real ID (field survey ID) field in the edit panel now has a scan button. Aim the camera at the barcode or QR code on the tree tag and the number is filled in automatically, which avoids typing long IDs on a phone. When the device has more than one camera, the default one can be chosen from the ☰ menu.
3. **Filter trees by attribute** — Choose DBH, height, height to first branch, or growth window as the displayed attribute, then use the filter button to cycle through "show all", "only trees with a value", and "only trees missing a value". This makes it easy to spot trees that have not been measured yet or that still need a second check. The filter only affects what is drawn on the canvas; the data itself and the exported CSV are unchanged.
4. **Record Mode with GPS positioning** — The ☰ menu switches between Match Mode and Record Mode. Record Mode is meant for plots without LiDAR data: the phone keeps updating the GPS position and draws your walking track on the canvas, and when you stand in front of a tree you tap 📍 to add it at the current location. Latitude, longitude, accuracy, and time are saved with the tree, and the edit panel opens so you can add the tree ID, DBH, and other attributes — record while you walk.

---

## Platform

- **Web** — open `index.html` in any browser
- **Android** — packaged as an APK via Capacitor; core data features and imported custom base images work offline, while online tile imagery needs a network connection

## Workflow

TreeMapper offers two working modes, switched from the ☰ menu in the top-right corner.

### Match Mode (default) — verify LiDAR-derived trees

```
LiDAR Scan → Single-tree Segmentation → CSV Export
                      ↓
              Import into TreeMapper
                      ↓
         Field Verification on Phone/Tablet
                      ↓
              Export Completed CSV
```

1. **LiDAR scanning + segmentation** — acquire the plot point cloud with terrestrial, backpack, or UAV LiDAR, then run single-tree segmentation to generate seed points (`lidar_id, x, y`).
2. **Import** — load the seed-point CSV with one tap; the trees appear immediately on the 2D canvas.
3. **Field verification** — take the phone or tablet into the plot, match each tree on the canvas with the physical tree, and record DBH, height, notes, and so on. The scan button can read a tree tag straight into Real ID.
4. **Export** — export the completed CSV; it contains both the original and the rotation-adjusted coordinates.

### Record Mode — collect trees with GPS only

Use this mode when no LiDAR data exists, for example for a temporary plot or a supplementary survey:

1. Open the ☰ menu and choose **Record Mode**; the app starts reading the GPS position.
2. Walk through the plot; the current GPS point and your track are drawn on the canvas, and the coordinate, accuracy, and status readout refreshes roughly every two seconds. Refreshes update the position and track without moving the view; press **🎯 Locate** when you want to center on the current position, keeping the current zoom level.
3. In front of each tree, press **📍 Add point** to create a tree at the current position. Its latitude, longitude, accuracy, and time are stored with it.
4. Complete the tree ID, Real ID (scan or type), DBH, height, and other attributes in the edit panel.
5. Export the CSV; recorded trees keep their GPS coordinates.

## Features

### Working Modes

- **Match Mode** — the original workflow: verify and correct LiDAR single-tree data against the canvas.
- **Record Mode** — GPS-based recording for plots without point-cloud data. The walking track, the current position, and recorded trees share one coordinate system, so they stay aligned when you pan, zoom, or rotate. GPS refreshes no longer move the view automatically; use the **🎯 Locate** button at the bottom to return to the current position.
- **Mode menu (☰)** — switch modes, open Base Imagery, choose the default camera, and toggle 中文 / EN.
- **Base imagery** — online tile imagery plus a custom base image, each with its own opacity setting.

### Data Management

- **Built-in fields** — Lidar ID, X, Y, DBH, height, height to first branch, growth window, Real ID, species, and notes; species (`species` / `树种`) is a built-in default field and cannot be duplicated as a custom field
- **Custom fields** — set only in the CSV field-mapping dialog; text, number, date, select, and checkbox types with unit, required, default value, ordering, table visibility, and enable/disable. The dialog's **Manage fields** button edits, disables, or deletes definitions
- **CSV Import** — auto-detects field mapping, supports UTF-8 / GBK encoding, optional unit conversion; species columns map directly to the built-in field; custom fields map CSV columns by field name, and new fields can be created directly in the mapping dialog either from a CSV column or with no CSV source
- **Coordinate type** — the CSV mapping dialog marks a file as Local X/Y (metres) or WGS84 longitude/latitude; only longitude/latitude data can show online tiles (a custom base image still works with local coordinates)
- **CSV Export** — exports rotated coordinates plus all attributes (including species) and enabled custom fields, with a BOM header for Excel compatibility
- **Auto-save** — edits persist automatically in IndexedDB; close and reopen without data loss
- **Operation History** — every add/edit/delete is logged; full undo/redo and rollback to any point
- **Clear All** — reset all trees and boundary points, with a confirmation when data exists

### Canvas and Display

- **Pan** — single-finger drag
- **Zoom** — two-finger pinch zooms the map around the initial anchor without drift; while the custom base image is unlocked, pinching on the image resizes the image itself, and pinching outside it still zooms the map
- **Rotate** — bottom slider adjusts the rotation angle (0–360°), with a lock option
- **Labels** — toggle Tree ID and Real ID independently; tree markers, labels, and boundary numbers have white outer outlines for legibility over imagery
- **Attribute display** — print DBH, height, height to first branch, growth window, species, or a custom field next to each tree
- **Attribute filter** — cycle all / has value / missing value for the selected attribute
- **DBH scale** — slider adjusts tree marker size
- **Record status** — in Record Mode, live latitude/longitude, accuracy, status, and refresh time; the **🎯 Locate** button recenters on demand
- **Base imagery (online tiles)** — longitude/latitude data only; Esri and custom XYZ/WMTS sources, adjustable opacity, rotates/zooms with the canvas, attribution shown
- **Custom base image** — import TIF/TIFF, PNG, JPG, or WebP; select and drag it on the canvas, pinch on the image to resize it, fix/unlock its position, and adjust width, rotation, and opacity; stored on-device, one image per coordinate system
- **Coordinate grid** — can be toggled in the Base Imagery panel

### Tree Editing

- Tap a tree — the first tap highlights it in red, a second tap opens the edit panel
- Long-press empty canvas — add a tree at the crosshair
- Real ID scan button — read a tree tag's barcode or QR code into the field
- Edits are auto-saved and written to the operation log

### Tree Colors

| Source | Fill | Border |
|--------|------|--------|
| Imported | 🟢 Green | Dark green |
| Added | 🟡 Yellow | Dark yellow |
| Selected | 🔴 Red | Dark red |

### Data Table

- Tap the 📊 tree-count badge to open
- Click any column header to sort ascending → descending → default
- ⊕ button centers the tree on the canvas
- Click a row to open the edit panel
- Panel edits refresh the table in real time

### Plot Boundary

- Import a boundary point file via the 📍 button (supports the `Index,X,Y,Z,...` format)
- Displayed as small black dots on the canvas
- Rotates in sync with the main canvas
- Persisted automatically across sessions
- Not included in tree save/export operations

### Other

- **Undo / Redo** — ↩ / ↪ buttons and keyboard shortcuts (`Ctrl+Z` / `Ctrl+Shift+Z`)
- **Operation Log** — expandable bottom panel
- **Language** — toggle between 中文 / EN from the ☰ menu

---

## Data Format

Import CSV files (UTF-8 or GBK encoding) with the following fields:

| Field | Required | Description |
|-------|:--------:|-------------|
| `lidar_id` / `id` | ✅ | Unique tree identifier |
| `x` | ✅ | X coordinate; specify local metres or longitude in the mapping dialog |
| `y` | ✅ | Y coordinate; specify local metres or latitude in the mapping dialog |
| `dbh` | | Diameter at breast height (cm) |
| `height` | | Tree height (m) |
| `branch_height` | | Height to first branch (m) |
| `window` | | Growth window |
| `real_id` | | Field survey ID (tree-tag number) |
| `species` / `树种` | | Tree species (built-in default field) |
| `notes` | | Remarks |

A field-mapping dialog handles mismatched column names automatically. Enabled custom fields also appear in that dialog and auto-match a CSV header with the same name; columns that are not defined yet can be turned into a custom field directly from the dialog, and fields with no CSV source can also be added. Field definitions are edited only from this import dialog. Exported custom columns are appended after the fixed columns. No dedicated coordinate-type column is written by the current export, so when re-importing exported longitude/latitude data, choose “WGS84 longitude/latitude” in the mapping dialog.

---

## Base imagery sources and limits

- **Built-in source** — Esri World Imagery, a public tile endpoint with no API key. Imagery is copyright Esri, Vantor, Earthstar Geographics, and the GIS User Community; attribution is shown in the app and use must follow Esri's terms. In some rural/forested areas, zoom 19 and above only returns no-data placeholder tiles, so the built-in source is capped at 18.
- **Custom source** — an XYZ / WMTS URL template with `{z}`, `{x}`, `{y}`, `{-y}` (TMS), `{TILEMATRIX}`, `{TILECOL}`, and `{TILEROW}` placeholders. For China, an authorized WMTS source such as Tianditu can be used with your own key.
- **Coordinates** — the basemap only applies to WGS84 / CGCS2000 longitude/latitude data. Local X/Y metre data in Match Mode has no georeference and no imagery is overlaid. GCJ-02 (AMap, Tencent) and BD-09 (Baidu) tiles need a coordinate transform first.
- **Online only** — this version loads tiles online and does not download them or support offline tile packs. Without a network the basemap is unavailable, while tree data still works.
- **Why is it not showing?** The Base Imagery panel and canvas status line report the reason: online tiles disabled, not longitude/latitude data, waiting for a GPS fix, no tile URL, or a network/tile load failure. If a CSV's X/Y holds longitude/latitude but was imported as local coordinates, re-import it and select “WGS84 longitude/latitude” in the mapping dialog.
- **Custom image** — import TIF/TIFF, PNG, JPG, or WebP under Custom base image. One image is stored for each coordinate system (local X/Y and WGS84 longitude/latitude). After import it is selected automatically: drag it into position, pinch on the image to resize it, then tap **Fix position**. The panel can unlock it, delete it, or adjust width, rotation, and opacity. Custom images are stored in IndexedDB on this device and work offline.
- **TIF notes** — TIF files are decoded as plain images; GeoTIFF georeferencing and world files are not read, so alignment is manual. Only the first page is used. Common TIFF compression (including Deflate/LZW/JPEG) is supported. A single image may have up to 40 megapixels; if the long side exceeds 6000 pixels it is scaled down before saving.
- **Layer order** — the custom image is drawn above online tiles and below trees/boundaries; the coordinate grid is drawn over it when enabled.
- **Accuracy** — public satellite imagery and manually aligned custom images both have geometric error; use them to find trees and confirm positions, not as a survey reference.

---

## Building the APK

```bash
npm install     # first time only
npm run sync    # copy www/ into the Android project (cap sync android)
npm run apk     # outputs android/app/build/outputs/apk/debug/app-debug.apk
```

- You can also open the `android/` folder in Android Studio.
- Capacitor 8 requires JDK 21; if `JAVA_HOME` points at JDK 17,
  `android/gradle.properties` already pins `org.gradle.java.home` to JDK 21.
- The app entry is the single-file build:
  `treemapper-menu-record-v18.html` → `index.html` → `www/index.html`
  (dependencies are inlined). Keep these three in sync, then run `npm run sync`.
- Permissions: camera (barcode), location (GPS track recording), file access (CSV import/export and base-image import), network (online base imagery).

---

## Architecture

```
treemapper-menu-record-v18.html  → Single-file source (edit this one)
index.html                       → Browser entry (same file)
www/index.html                   → Capacitor webDir entry (same file)
www/sample_data.csv              → 15 sample trees (local coordinates)
www/sample_gps_lonlat.csv        → 20 simulated WGS84 trees near Beijing Olympic Forest Park
www/sample_boundary.txt          → Sample plot boundary
```

The app is a single-file build: all styles, PapaParse, the ZXing scanner, UTIF.js, and pako are inlined
in the HTML, so there is no external js/css dependency. The page also contains separate `CustomFields`
and `Basemap` modules for custom attributes and base imagery (online tiles and custom TIFF/image overlays).

The Android build exposes native file-picker access via `MainActivity.java` through `ImportHelper` /
`ExportHelper`; the splash screen has been removed, so the app goes straight to the WebView.

---

## Test Data

- `sample_data.csv` — 15 sample trees (local coordinates)
- `sample_gps_lonlat.csv` — 20 simulated WGS84 trees for testing base imagery; see `sample_gps_lonlat_README.md` for import notes
