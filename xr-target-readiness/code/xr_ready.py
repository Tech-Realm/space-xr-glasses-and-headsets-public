#!/usr/bin/env python3
"""Static WebXR readiness lint for a built site folder. Exit 1 on any FAIL.
usage: xr_ready.py <site-dir>"""
import os, re, sys
root = sys.argv[1]
text, headers = "", ""
for dp, _, fs in os.walk(root):
    for f in fs:
        p = os.path.join(dp, f)
        if f.endswith((".html", ".js", ".mjs")):
            text += open(p, errors="replace").read() + "\n"
        if f == "_headers":
            headers += open(p).read()
checks = [
    ("viewport meta tag", re.search(r'<meta[^>]+name=["\']viewport', text)),
    ("session requested inside a click/select handler", re.search(r"(onclick|addEventListener\(['\"](click|select)['\"])[\s\S]{0,800}requestSession", text) or re.search(r"function\s+start[\s\S]{0,400}requestSession[\s\S]*onclick\s*=\s*\(\)\s*=>\s*start", text)),
    ("isSessionSupported checked before showing buttons", "isSessionSupported" in text),
    ("local-floor with fallback to local", "local-floor" in text and re.search(r"['\"]local['\"]", text)),
    ("optional (not required) features", "optionalFeatures" in text and "requiredFeatures" not in text),
    ("Permissions-Policy allows xr-spatial-tracking", re.search(r"Permissions-Policy:.*xr-spatial-tracking", headers)),
    ("no plain-http asset URLs", not re.search(r"['\"]http://(?!localhost|127\.0\.0\.1)", text)),
]
bad = 0
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name); bad += 0 if ok else 1
print("XR READY" if not bad else "XR NOT READY (%d)" % bad); sys.exit(1 if bad else 0)
