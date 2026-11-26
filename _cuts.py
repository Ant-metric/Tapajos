data = open(r"TAPAJOS_files/_app-19928b70f532d5b6.js.transferir", encoding="utf-8", errors="replace").read()

# locale
for needle in ["defaultLocale", "NEXT_LOCALE", "locale"]:
    i = 0
    c = 0
    while c < 4:
        j = data.find(needle, i)
        if j < 0:
            break
        c += 1
        print(f"\n## {needle} @{j}")
        print(data[max(0, j-120):j+180].replace("\n", " "))
        i = j + len(needle)

print("\n\n===== click on context =====")
j = data.find("click on")
print(data[j-80:j+200])

print("\n\n===== cuts of meat nearby product titles =====")
# search title objects near cow
j = data.find("cuts of meat")
print("cuts idx", j)
# search for arrays of cut names
import re
# look for ribeye tenderloin etc
for word in ["Tenderloin", "Ribeye", "Striploin", "Brisket", "Sirloin", "fillet", "Fillet", "Chuck"]:
    print(word, data.find(word))
