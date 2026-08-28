import re
import urllib.request

UA = {"User-Agent": "Mozilla/5.0"}


def get(url: str) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def css_hrefs(html: str) -> list[str]:
    return re.findall(r'href=["\']([^"\']+\.css[^"\']*)["\']', html)


html = get("http://demo-site.local/about-us/?hover=1")
hrefs = css_hrefs(html)
print("ABOUT css count", len(hrefs))
for h in hrefs:
    if any(x in h for x in ("elementor", "post-394", "post-378", "post-385", "post-388")):
        print(" ", h[:200])

for needle in ("post-378", "post-394", "post-385", "post-388"):
    matches = [h for h in hrefs if needle in h]
    if not matches:
        print("MISSING LINK", needle)
        continue
    url = matches[0]
    if not url.startswith("http"):
        url = "http://demo-site.local" + url
    css = get(url)
    hover_white = bool(re.search(r"heading-title:hover[^}]*#fff", css, re.I))
    hover_blue = bool(re.search(r"heading-title:hover[^}]*#1e3a8a", css, re.I))
    print(
        f"LIVE {needle} len={len(css)} hover_blue={hover_blue} hover_white={hover_white}"
    )
    if needle == "post-378":
        m = re.search(r".elementor-heading-title:hover.{0,220}", css)
        print(" KIT RULE", m.group(0) if m else "MISSING")
    if needle == "post-385":
        m = re.search(r"n-menu-title-color-hover:[^;]+", css)
        print(" NAV HOVER", m.group(0) if m else "MISSING")

# Scan all linked CSS for white heading hover
white_hits = []
blue_hits = []
for h in hrefs:
    url = h if h.startswith("http") else "http://demo-site.local" + h
    try:
        css = get(url)
    except Exception as e:
        print("FAIL", url, e)
        continue
    if re.search(r"heading-title:hover[^}]*#(fff|ffffff|fff\b)", css, re.I):
        white_hits.append(url)
    if re.search(r"heading-title:hover[^}]*#1e3a8a", css, re.I):
        blue_hits.append(url.split("/")[-1][:60])
print("white heading hover files", white_hits)
print("blue heading hover files", blue_hits)

print("\n=== PMI ===")
phtml = get("https://pmicorp.in/services/industrial-engineering-services/")
pcss = css_hrefs(phtml)
print("PMI css count", len(pcss))
found = []
for h in pcss:
    url = h if h.startswith("http") else "https://pmicorp.in" + h
    if not any(x in url for x in ("elementor", "theme", "custom", "hello", "post-")):
        continue
    try:
        css = get(url)
    except Exception:
        continue
    for pat in (
        r"heading-title:hover[^{]*\{[^}]+",
        r"h[1-6][^{]{0,60}:hover[^{]{0,20}\{[^}]{0,140}",
        r"a:hover[^{]{0,10}\{[^}]{0,80}color:[^;}]+",
    ):
        for m in re.finditer(pat, css, re.I):
            s = m.group(0)
            if "color" in s.lower() and any(
                x in s.lower() for x in ("1273", "1e3a", "#00", "blue", "#1c", "#0")
            ):
                found.append((url.split("/")[-1][:55], s[:180]))

# also search inline style tags
for m in re.finditer(
    r"heading-title:hover[^{]*\{[^}]+|h[1-6][^{]{0,40}:hover[^{]{0,10}\{[^}]{0,120}",
    phtml,
    re.I,
):
    found.append(("INLINE", m.group(0)[:180]))

print("PMI hover hits", len(found))
for a, b in found[:20]:
    print(a, "=>", b)

# PMI accent colors
print("PMI #1273EB count", phtml.lower().count("1273eb"))
print("PMI #1e3a8a count", phtml.lower().count("1e3a8a"))
