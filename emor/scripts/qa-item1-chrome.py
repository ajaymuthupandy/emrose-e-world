import re
from playwright.sync_api import sync_playwright

PAGES = [
    "http://demo-site.local/about-us/?hover=1",
    "http://demo-site.local/services/?hover=1",
    "http://demo-site.local/?hover=1",
]

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME, headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    for url in PAGES:
        page.goto(url, wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(800)
        samples = page.evaluate(
            """() => {
              const pick = (sel) => [...document.querySelectorAll(sel)].filter(el => {
                const r = el.getBoundingClientRect();
                const t = (el.textContent || '').trim();
                return t && r.width > 20 && r.height > 10 && r.bottom > 0 && r.top < innerHeight + 2000;
              }).slice(0, 6);
              const rgb = (el) => getComputedStyle(el).color;
              const headings = pick('.elementor-widget-heading .elementor-heading-title, h1.elementor-heading-title, h2.elementor-heading-title');
              const navs = pick('.e-n-menu-title-text');
              return {
                headings: headings.map(el => ({text: el.textContent.trim().slice(0,60), rest: rgb(el), selector: el.className})),
                navs: navs.slice(0,3).map(el => ({text: el.textContent.trim().slice(0,40), rest: rgb(el)})),
                kitHasBlue: [...document.styleSheets].some(s => {
                  try { return [...s.cssRules].some(r => r.cssText && r.cssText.includes('heading-title:hover') && r.cssText.includes('#1e3a8a')); }
                  catch { return false; }
                }),
                kitHasWhiteHover: [...document.styleSheets].some(s => {
                  try { return [...s.cssRules].some(r => r.selectorText && r.selectorText.includes('heading-title:hover') && /#fff(fff)?\\b/i.test(r.cssText)); }
                  catch { return false; }
                })
              };
            }"""
        )
        print("PAGE", url)
        print(" kitHasBlue", samples.get("kitHasBlue"), "kitHasWhiteHover", samples.get("kitHasWhiteHover"))
        targets = page.locator("h1.elementor-heading-title, h2.elementor-heading-title").filter(has_text=re.compile(r".+"))
        n = min(targets.count(), 4)
        for i in range(n):
            loc = targets.nth(i)
            try:
                loc.scroll_into_view_if_needed(timeout=3000)
                text = loc.inner_text().strip()[:50]
                rest = loc.evaluate("el => getComputedStyle(el).color")
                loc.hover(timeout=3000)
                page.wait_for_timeout(60)
                hover = loc.evaluate("el => getComputedStyle(el).color")
                print(f"  H rest={rest} hover={hover} text={text!r}")
            except Exception as e:
                print("  skip", i, str(e).splitlines()[0][:120])
        nav = page.locator(".e-n-menu-title-text").filter(has_text="About")
        if nav.count():
            nav.first.hover(timeout=3000)
            page.wait_for_timeout(60)
            hover = nav.first.evaluate("el => getComputedStyle(el).color")
            rest_js = page.evaluate(
                """() => {
                  const el = document.querySelector('.e-n-menu-title-text');
                  return el ? getComputedStyle(el).color : null;
                }"""
            )
            print("  NAV hover(About)=", hover, "sampleRest", rest_js)
    browser.close()
