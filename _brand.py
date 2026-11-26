data = open(r"TAPAJOS_files/_app-19928b70f532d5b6.js.transferir", encoding="utf-8", errors="replace").read()
for needle in ['"pro"', "'pro'", '"meat"', "pro-word", "PROmeat", "baseTitle"]:
    i = 0
    c = 0
    print(f"\n######## {needle}")
    while c < 6:
        j = data.find(needle, i)
        if j < 0:
            break
        # skip if it's inside a long minified library by requiring nearby letters
        snippet = data[max(0, j-70):j+90]
        if "function" in snippet and needle not in ('"pro"', '"meat"', "pro-word", "PROmeat"):
            i = j + len(needle)
            continue
        c += 1
        print(f"@{j} {snippet.replace(chr(10),' ')}")
        i = j + len(needle)
    print("shown", c)
