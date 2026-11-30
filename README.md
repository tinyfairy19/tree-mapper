# Tree Mapper

> A mobile offline tool for field tree data viewing, verification, and editing.

[**简体中文**](README_CN.md)

---

## Version

Current release: **v1.1** (single-file build 18). See [Releases](https://github.com/tinyfairy19/tree-mapper/releases) for the full history.

### What's New in v1.1

1. **Refined display interface** — The bottom control bar is now grouped by purpose: view settings (rotation, DBH scale) and display settings (Tree ID / Real ID labels, the attribute shown next to each tree, and filtering) each sit on their own row, so related controls are easier to find and the screen stays uncluttered. In Record Mode, a status line above the canvas shows the live GPS coordinates, accuracy, and refresh time, keeping the information you need while walking in sight.
2. **Scan to fill the tree-tag number** — The Real ID (field survey ID) field in the edit panel now has a scan button. Aim the camera at the barcode or QR code on the tree tag and the number is filled in automatically, which avoids typing long IDs on a phone. When the device has more than one camera, the default one can be chosen from the ☰ menu.
3. **Filter trees by attribute** — Choose DBH, height, height to first branch, or growth window as the displayed attribute, then use the filter button to cycle through "show all", "only trees with a value", and "only trees missing a value". This makes it easy to spot trees that have not been measured yet or that still need a second check. The filter only affects what is drawn on the canvas; the data itself and the exported CSV are unchanged.
4. **Record Mode with GPS positioning** — The ☰ menu switches between Match Mode and Record Mode. Record Mode is meant for plots without LiDAR data: the phone keeps updating the GPS position and draws your walking track on the canvas, and when you stand in front of a tree you tap 📍 to add it at the current location. Latitude, longitude, accuracy, and time are saved with the tree, and the edit panel opens so you can add the tree ID, DBH, and other attributes — record while you walk.

---

## Platform

- **Web** — open `index.html` in any browser
- **Android** — packaged as an APK via Capacitor, fully offline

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
2. Walk through the plot; the current GPS point and your track are drawn on the canvas, and the coordinate and accuracy readout refreshes roughly every two seconds.
3. In front of each tree, press **📍 Add point** to create a tree at the current position. Its latitude, longitude, accuracy, and time are stored with it.
4. Complete the tree ID, Real ID (scan or type), DBH, height, and other attributes in the edit panel.
5. Export the CSV; recorded trees keep their GPS coordinates.

## Features

### Working Modes

- **Match Mode** — the original workflow: verify and correct LiDAR single-tree data against the canvas.
- **Record Mode** — GPS-based recording for plots without point-cloud data. The walking track, the current position, and recorded trees share one coordinate system, so they stay aligned when you pan, zoom, or rotate.
- **Mode menu (☰)** — switch modes, choose the default camera, and toggle 中文 / EN.

### Data Management

- **CSV Import** — auto-detects field mapping, supports UTF-8 / GBK encoding, optional unit conversion
- **CSV Export** — exports rotated coordinates plus all attributes, with a BOM header for Excel compatibility
- **Auto-save** — edits persist automatically in IndexedDB; close and reopen without data loss
- **Operation History** — every add/edit/delete is logged; full undo/redo and rollback to any point
- **Clear All** — reset all trees and boundary points, with a confirmation when data exists

### Canvas and Display

- **Pan** — single-finger drag
- **Zoom** — two-finger pinch, locks the anchor point without drift
- **Rotate** — bottom slider adjusts the rotation angle (0–360°), with a lock option
- **Labels** — toggle Tree ID and Real ID independently
- **Attribute display** — print DBH, height, height to first branch, or growth window next to each tree
- **Attribute filter** — cycle all / has value / missing value for the selected attribute
- **DBH scale** — slider adjusts tree marker size
- **Record status** — in Record Mode, live latitude/longitude, accuracy, and refresh time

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
| `x` | ✅ | X coordinate (m) |
| `y` | ✅ | Y coordinate (m) |
| `dbh` | | Diameter at breast height (cm) |
| `height` | | Tree height (m) |
| `branch_height` | | Height to first branch (m) |
| `window` | | Growth window |
| `real_id` | | Field survey ID (tree-tag number) |
| `notes` | | Remarks |

A field-mapping dialog handles mismatched column names automatically.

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
- Permissions: camera (barcode), location (GPS track recording), file access (CSV import/export).

---

## Architecture

```
treemapper-menu-record-v18.html  → Single-file source (edit this one)
index.html                       → Browser entry (same file)
www/index.html                   → Capacitor webDir entry (same file)
www/sample_data.csv              → 15 sample trees
www/sample_boundary.txt          → Sample plot boundary
```

The app is a single-file build: all styles, PapaParse and the ZXing scanner are inlined in the HTML,
so there is no external js/css dependency.

The Android build exposes native file-picker access via `MainActivity.java` through `ImportHelper` /
`ExportHelper`; the splash screen has been removed, so the app goes straight to the WebView.

---

## Test Data

- `sample_data.csv` — 15 sample trees
