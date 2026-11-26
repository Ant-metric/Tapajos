import os

needles = [
    "Marbled",
    "professionals",
    "taste. quality",
    "NAMP",
    "horeca",
    "Promeat",
    "culinary",
    "pastures",
]
root = "TAPAJOS_files"
for name in os.listdir(root):
    path = os.path.join(root, name)
    if not os.path.isfile(path):
        continue
    data = open(path, "rb").read()
    hits = [n for n in needles if n.encode() in data]
    if hits:
        print(f"{name} {len(data)} {hits}")

html = open("TAPAJOS.html", "rb").read()
print("--- html hits", [n for n in needles if n.encode() in html])
# script srcs
import re
text = html.decode("utf-8", "replace")
srcs = re.findall(r'<script[^>]+src="([^"]+)"', text)
print("SCRIPTS", len(srcs))
for s in srcs:
    print(s)
