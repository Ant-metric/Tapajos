import re

data = open(r"TAPAJOS_files/_app-19928b70f532d5b6.js.transferir", encoding="utf-8", errors="replace").read()
start = data.find('ABOUT:{ru:(0,i.tp)("')
end = data.find("];var Header_Header", start)
chunk = data[start:end]
keys = re.findall(r'([A-Z][A-Z0-9_]*):\{ru:\(0,i\.tp\)\("((?:\\.|[^"\\])*)"\),en:\(0,i\.tp\)\("((?:\\.|[^"\\])*)"\)\}', chunk)
print("parsed", len(keys))
# homepage-relevant prefixes
keep_prefix = (
    "HEADER", "FOOTER", "PRODUCTION", "HORECA", "MISSION", "COW", "VIDEO",
    "FORM", "ABOUT", "CATALOG", "MENU", "NAV", "PRELOADER", "QUALITY",
    "TRICK", "COOKIE", "COMMON",
)
out = []
for k, ru, en in keys:
    out.append(f"{k}\n  RU: {ru}\n  EN: {en}\n")
open("_keys.txt", "w", encoding="utf-8").write("\n".join(out))
print("wrote", len(out))

# products / cuts
for needle in ["steak", "Ribeye", "product", "cuts", "click on"]:
    i = data.lower().find(needle.lower())
    print(needle, i)

html = open("TAPAJOS.html", encoding="utf-8", errors="replace").read()
i = html.find("pro-word")
print("\nHTML pro-word context:\n")
print(html[i-100:i+800])
