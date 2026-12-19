# Dashboard explainer: how to read the Intranet Analytics dashboard

A hand-drawn, nine-step guided tour of the Intranet Analytics sample dashboard. Each step zooms the sketch to one part of the dashboard, redraws it with a pen-stroke animation and adds hand-drawn circles, arrows and notes. The card beside it explains what you are looking at, how to read it and what the data says. Step 3 has a quick check you answer before moving on.

## Steps

1. Meet the dashboard: the whole sketch draws itself in, and the tabs get circled.
2. The headline numbers: the four tiles count up, this week's views get circled and an arrow notes that homepage views are counted separately.
3. The unique-users trap: the unique-users tile gets circled and underlined, followed by a quick check.
4. Reading the weekly trend: both lines draw in, and the peak week gets circled and labelled.
5. News is climbing: the pages line fades, the news line redraws, and an arrow runs from the first week to the last.
6. When new content lands: green dashes for new posts draw along the axis, and the busiest week gets circled with an arrow to its news views.
7. What people read this week: the bars sketch in with hatching, and the top item gets underlined.
8. News vs pages, all time: the split bar draws in, the boundary gets circled and the views per item are compared.
9. What the data says: the view zooms back out and three takeaways get ticked off.

## Use it in SharePoint

1. Download [`dashboard-explainer.html`](dashboard-explainer.html). This is the SharePoint-ready file.
2. In your SharePoint site, open Site Pages and upload the HTML page.
3. The page uses the SharePoint-provided D3 library through the library manifest in the file. You don't need to add anything else.

## Files in this folder

- `index.html` is the GitHub Pages demo. It keeps the same library manifest. Outside SharePoint, it loads D3 7.9.0 from jsDelivr only when `window.d3` is missing.
- `dashboard-explainer.html` is the SharePoint-ready copy. It expects SharePoint to supply D3. If D3 is not there after five seconds, the step cards still work without the sketch.
- `src/` holds the template, the data and `build.py`, which writes both HTML files.

The hand-drawn look is built in the page on top of D3: jittered strokes, hatching, loose ellipses and arrows, all drawn in with stroke-dash animation. There is no extra drawing library. With reduced motion turned on, every step shows its finished drawing straight away.
