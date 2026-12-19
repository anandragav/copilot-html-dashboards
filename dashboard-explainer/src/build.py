#!/usr/bin/env python3
"""Builds the demo (index.html) and the SharePoint-ready file from template.html + data.json."""
import json, pathlib
here = pathlib.Path(__file__).parent
tpl = (here / 'template.html').read_text()
data = json.dumps(json.loads((here / 'data.json').read_text()), separators=(',', ':')).replace('</', '<\\/')
demo_loader = """/* Hosts outside SharePoint: load D3 only when the host has not already provided it. */
if(!(window.d3&&d3.select&&d3.line)){var sc=document.createElement('script');sc.src='https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js';sc.async=true;sc.crossOrigin='anonymous';document.head.appendChild(sc);}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();"""
sp_loader = "if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();"
out = here.parent
(out / 'index.html').write_text(tpl.replace('__DATA__', data).replace('__WAIT__', '15000').replace('__LOADER__', demo_loader))
(out / 'dashboard-explainer.html').write_text(tpl.replace('__DATA__', data).replace('__WAIT__', '5000').replace('__LOADER__', sp_loader))
print('built', out / 'index.html', out / 'dashboard-explainer.html')
