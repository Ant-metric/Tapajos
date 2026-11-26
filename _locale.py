data = open(r"TAPAJOS_files/_app-19928b70f532d5b6.js.transferir", encoding="utf-8", errors="replace").read()
for needle in ["navigator.language", "locale", "defaultLocale", '"en"', "i18n", "pathname"]:
    print(needle, data.lower().count(needle.lower()))

# find locale provider snippet
i = data.find("defaultLocale")
print("defaultLocale idx", i)
if i > 0:
    print(data[i-200:i+400])

i = data.find("NEXT_LOCALE")
print("\nNEXT_LOCALE", i)
if i > 0:
    print(data[max(0,i-300):i+400])
