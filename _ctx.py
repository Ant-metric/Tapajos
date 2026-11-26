import re

data = open(r"TAPAJOS_files/_app-19928b70f532d5b6.js.transferir", encoding="utf-8", errors="replace").read()
needles = ["Marbled", "professionals", "taste. quality", "NAMP", "Promeat", "culinary", "pastures", "Catalog", "About", "Contacts"]
for n in needles:
    idx = 0
    c = 0
    while True:
        i = data.find(n, idx)
        if i < 0:
            break
        c += 1
        start = max(0, i - 180)
        end = min(len(data), i + 220)
        snippet = data[start:end].replace("\n", " ")
        print(f"\n===== {n} #{c} @ {i} =====")
        print(snippet)
        idx = i + len(n)
        if c >= 3:
            break
    print(f"--- total shown for {n}: {c}")
