# People Skills Globe

An interactive D3 globe and flat world map for exploring confirmed team skills, office locations, and live local time across hubs. Built as a single-file Copilot in SharePoint HTML dashboard with zero app catalog deployment and zero external data dependencies.

## Features

- **Globe and Flat views:** Drag-to-rotate 3D orthographic globe with wheel zoom, plus a 2D Natural Earth flat map toggle.
- **Four map styles:** Night, Day, Blueprint, and Minimal, plus a live solar day/night terminator toggle (on by default).
- **Skill filtering:** Search skills or click any skill chip to highlight matching locations while dimming other hubs.
- **Pop-out city and person cards:** Click any pin to view colleagues, live local time, and all confirmed skills without inner scrollbars.

## Use it in SharePoint

1. Download [`people-skills-globe.html`](people-skills-globe.html). This is the SharePoint-ready file.
2. Upload it to a SharePoint Site Pages or Documents library and open it in the SharePoint HTML viewer.
3. The page uses SharePoint's native `ka-lib-manifest` (`["d3"]`) with embedded world geometry and zero external script requests.

## Files in this folder

- `index.html` is the GitHub Pages demo using the fictional 22-person Lumen sample team across 13 cities. Outside SharePoint, it loads D3 7.9.0 from jsDelivr only when `window.d3` is missing.
- `people-skills-globe.html` is the SharePoint-ready copy with zero external script URLs.
