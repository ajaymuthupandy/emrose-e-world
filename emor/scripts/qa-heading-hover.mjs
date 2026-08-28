export default async function run(page) {
  const pages = [
    "http://demo-site.local/about-us/?hover=1",
    "http://demo-site.local/services/?hover=1",
    "http://demo-site.local/?hover=1",
    "http://demo-site.local/career-corner/?hover=1",
  ];
  const out = [];
  for (const url of pages) {
    await page.goto(url, { waitUntil: "networkidle", timeout: 45000 });
    const result = await page.evaluate(() => {
      const headings = [...document.querySelectorAll("h1.elementor-heading-title, h2.elementor-heading-title, h3.elementor-heading-title, .elementor-heading-title")];
      const navLinks = [...document.querySelectorAll(".elementor-nav-menu a, nav a, .e-n-menu-title")];
      const sample = (els, n = 8) =>
        els.slice(0, n).map((el) => {
          const cs = getComputedStyle(el);
          const dummy = el.cloneNode(true);
          dummy.style.position = "absolute";
          dummy.style.left = "-9999px";
          dummy.classList.add("__hoverprobe");
          el.parentNode.appendChild(dummy);
          dummy.matches; // force
          const hoverSheet = [];
          const color = cs.color;
          dummy.remove();
          return {
            tag: el.tagName,
            text: (el.textContent || "").trim().slice(0, 60),
            color,
            font: cs.fontFamily,
          };
        });

      const headingHover = headings.slice(0, 10).map((el) => {
        const before = getComputedStyle(el).color;
        el.classList.add("force-hover");
        const afterForce = getComputedStyle(el).color;
        el.classList.remove("force-hover");
        const csHover = (() => {
          try {
            return pageUndefined;
          } catch {
            return null;
          }
        })();
        return { text: (el.textContent || "").trim().slice(0, 70), before, afterForce };
      });

      return {
        title: document.title,
        headingCount: headings.length,
        headings: headingHover,
        nav: navLinks.slice(0, 10).map((el) => ({
          text: (el.textContent || "").trim().slice(0, 40),
          color: getComputedStyle(el).color,
        })),
      };
    });

    // Use Playwright hover for real computed hover color
    const headingLoc = page.locator("h1.elementor-heading-title, h2.elementor-heading-title").first();
    let hovered = null;
    if (await headingLoc.count()) {
      const box = await headingLoc.boundingBox();
      const rest = await headingLoc.evaluate((el) => getComputedStyle(el).color);
      await headingLoc.hover({ force: true });
      await page.waitForTimeout(150);
      hovered = await headingLoc.evaluate((el) => getComputedStyle(el).color);
      result.firstHeadingRest = rest;
      result.firstHeadingHover = hovered;
      result.firstHeadingText = await headingLoc.innerText();
    }

    const more = [];
    const locs = page.locator(".elementor-heading-title");
    const count = Math.min(await locs.count(), 6);
    for (let i = 0; i < count; i++) {
      const loc = locs.nth(i);
      const text = (await loc.innerText()).trim().slice(0, 50);
      const rest = await loc.evaluate((el) => getComputedStyle(el).color);
      await loc.hover({ force: true });
      await page.waitForTimeout(80);
      const hover = await loc.evaluate((el) => getComputedStyle(el).color);
      more.push({ text, rest, hover });
    }
    result.hoverSamples = more;

    const navLoc = page.locator(".elementor-nav-menu a, .e-n-menu-title-text").first();
    if (await navLoc.count()) {
      const rest = await navLoc.evaluate((el) => getComputedStyle(el).color);
      await navLoc.hover({ force: true });
      await page.waitForTimeout(80);
      const hover = await navLoc.evaluate((el) => getComputedStyle(el).color);
      result.navHover = { text: (await navLoc.innerText()).trim().slice(0, 40), rest, hover };
    }

    out.push({ url, ...result });
  }
  return out;
}
