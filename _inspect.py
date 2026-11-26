import re

html = open("TAPAJOS.html", encoding="utf-8", errors="replace").read()
print("LEN", len(html))
i = html.lower().find("<body")
body = html[i:]
body = re.sub(r"<script[\s\S]*?</script>", "", body, flags=re.I)
out = []
for m in re.finditer(r"<(/?)([a-zA-Z0-9]+)([^>]*)>", body):
    close, tag, attrs = m.group(1), m.group(2), m.group(3)
    interesting = tag.lower() in (
        "div", "section", "header", "footer", "nav", "main",
        "h1", "h2", "h3", "h4", "p", "a", "button", "form",
        "ul", "li", "span", "article",
    )
    if not interesting or close:
        continue
    cls = re.search(r'class="([^"]+)"', attrs)
    c = cls.group(1)[:90] if cls else ""
    if c or tag.lower() in ("h1", "h2", "h3", "section", "header", "footer", "nav", "main", "form"):
        out.append(f"{tag}.{c}" if c else tag)
print("blocks", len(out))
print("\n".join(out[:500]))
