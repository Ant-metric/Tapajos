data = open(r"TAPAJOS_files/_app-19928b70f532d5b6.js.transferir", encoding="utf-8", errors="replace").read()
start = data.find("ABOUT:{ru:")
print("start", start)
# find a reasonable end: the nav array starts later; dictionary likely ends before Header
end = data.find("];var Header_Header", start)
print("end marker", end)
# print dictionary in chunks by keys
chunk = data[start:end]
# split on "},{ " roughly by key pattern KEY:{
import re
parts = re.split(r"(?=[A-Z0-9_]+:\{ru:)", chunk)
print("keys", len(parts))
for p in parts:
    p = p.strip().rstrip(",")
    if not p:
        continue
    # shorten
    if len(p) > 500:
        p = p[:500] + "..."
    print(p)
    print("---")
