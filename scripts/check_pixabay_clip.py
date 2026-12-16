#!/usr/bin/env python3
"""Check Pixabay video ids before using them: keep only real filmed, non-AI clips.
Usage: PIXABAY_API_KEY=... python3 check_pixabay_clip.py 109146 120679 ...
Prints id, type, isAiGenerated, user, largest size, page URL and OK/SKIP. Key comes from the environment, never from a file in the repo."""
import json, os, sys, urllib.request
key = os.environ.get("PIXABAY_API_KEY")
if not key: sys.exit("Set PIXABAY_API_KEY")
for vid in sys.argv[1:]:
    req = urllib.request.Request(f"https://pixabay.com/api/videos/?key={key}&id={vid}", headers={"User-Agent": "doc-studio-check/1.0"})
    hits = json.load(urllib.request.urlopen(req, timeout=30)).get("hits", [])
    if not hits: print(vid, "NOT FOUND"); continue
    h = hits[0]; v = h.get("videos", {}); big = max(v.values(), key=lambda x: x.get("width", 0)) if v else {}
    ok = h.get("type") == "film" and not h.get("isAiGenerated", False)
    print(vid, h.get("type"), "ai=%s" % h.get("isAiGenerated"), h.get("user"), "%sx%s" % (big.get("width"), big.get("height")), h.get("pageURL"), "OK" if ok else "SKIP")
