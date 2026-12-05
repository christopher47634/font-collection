"""List .ttf/.txt files (with sizes) in google/fonts directories given as arguments."""
import json
import sys
import urllib.request

for d in sys.argv[1:]:
    try:
        data = json.load(urllib.request.urlopen(f"https://api.github.com/repos/google/fonts/contents/{d}"))
        files = [f"{x['name']} {x['size'] // 1024}K" for x in data if x["name"].endswith((".ttf", ".txt"))]
        print("==", d, " | ".join(files))
    except Exception as e:
        print("==", d, "ERR", e)
