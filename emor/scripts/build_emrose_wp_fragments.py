"""Extract clone HTML into WordPress-ready Elementor HTML fragments."""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

REF = Path(r"C:\Users\anura\Local Sites\demo-site\app\public\wp-content\uploads\emrose-ref")
EMROSE = Path(r"D:\Emrose")
OUT = REF / "wp"
PAGES = OUT / "pages"
IMG = "/wp-content/uploads/emrose-ref/assets/img/"

PAIRS = [
    ("product/north-facing-residential-plan.html", "/product/north-facing-residential-plan/"),
    ("product/south-facing-residential-plan.html", "/product/south-facing-residential-plan/"),
    ("product/west-facing-residential-plan.html", "/product/west-facing-residential-plan/"),
    ("product/east-facing-residential-plan.html", "/product/east-facing-residential-plan/"),
    ("product/first-floor-residential-plan.html", "/product/first-floor-residential-plan/"),
    ("north-facing-residential-plan.html", "/product/north-facing-residential-plan/"),
    ("south-facing-residential-plan.html", "/product/south-facing-residential-plan/"),
    ("west-facing-residential-plan.html", "/product/west-facing-residential-plan/"),
    ("east-facing-residential-plan.html", "/product/east-facing-residential-plan/"),
    ("first-floor-residential-plan.html", "/product/first-floor-residential-plan/"),
    ("../assets/img/", IMG),
    ('src="assets/img/', f'src="{IMG}'),
    ("src='assets/img/", f"src='{IMG}"),
    ("url('assets/img/", f"url('{IMG}"),
    ('url("assets/img/', f'url("{IMG}'),
    ("url(assets/img/", f"url({IMG}"),
    ('href="assets/img/', f'href="{IMG}'),
    ('data-product-img="assets/img/', f'data-product-img="{IMG}'),
    ("../index.html", "/"),
    ('href="index.html"', 'href="/"'),
    ("href='index.html'", "href='/'"),
    ("../about-us.html", "/about-us/"),
    ("about-us.html", "/about-us/"),
    ("../career-corner.html", "/career-corner/"),
    ("career-corner.html", "/career-corner/"),
    ("../projects.html", "/projects/"),
    ("projects.html", "/projects/"),
    ("../services.html#", "/services/#"),
    ("services.html#", "/services/#"),
    ("../services.html", "/services/"),
    ("services.html", "/services/"),
    ("../shop.html", "/shop/"),
    ("shop.html", "/shop/"),
    ("../contact.html", "/contact/"),
    ("contact.html", "/contact/"),
    ("../terms-and-conditions.html", "/terms-and-conditions/"),
    ("terms-and-conditions.html", "/terms-and-conditions/"),
    ("../privacy-policy.html", "/privacy-policy/"),
    ("privacy-policy.html", "/privacy-policy/"),
    ("../cart.html", "/cart/"),
    ("cart.html", "/cart/"),
]


def rewrite(html: str) -> str:
    for old, new in PAIRS:
        html = html.replace(old, new)
    return html


def first_tag(html: str, tag: str) -> str:
    m = re.search(rf"<{tag}\b[^>]*>.*?</{tag}>", html, re.S | re.I)
    return m.group(0) if m else ""


def styles(html: str) -> str:
    return "\n".join(re.findall(r"<style\b[^>]*>.*?</style>", html, re.S | re.I))


def body_od(html: str) -> str:
    m = re.search(r'<body[^>]*data-od-id="([^"]+)"', html)
    return m.group(1) if m else ""


def extra_scripts(html: str) -> str:
    out = []
    for m in re.finditer(r"<script\b([^>]*)>(.*?)</script>", html, re.S | re.I):
        if "site.js" in m.group(1) or "site-wp.js" in m.group(1):
            continue
        if "gsap" in m.group(1).lower():
            continue
        out.append(m.group(0))
    return "\n".join(out)


def page_html(raw: str) -> str:
    html = rewrite(raw)
    od = body_od(html)
    main = first_tag(html, "main")
    if not main:
        raise ValueError("No <main> found")
    parts = [f'<div class="emrose-page" data-od-id="{od}">']
    st = styles(html)
    if st:
        parts.append(st)
    parts.append(main)
    scripts = extra_scripts(html)
    if scripts:
        parts.append(scripts)
    parts.append("</div>")
    return "\n".join(parts)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"  {path.name}  {len(text)} bytes")


def patch_js(src: Path, dest: Path) -> None:
    js = src.read_text(encoding="utf-8")
    js = js.replace(
        "    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;",
        """    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    var pageRoot = document.querySelector('.emrose-page[data-od-id]');
    if (pageRoot) {
        document.body.setAttribute('data-od-id', pageRoot.getAttribute('data-od-id'));
    }

    function pathNorm(p) {
        p = (p || '').split('#')[0].split('?')[0];
        try { p = new URL(p, location.origin).pathname; } catch (e) {}
        p = (p || '/').replace(/\\/index\\.html$/i, '/').replace(/\\/+$/, '') || '/';
        return p;
    }""",
    )
    js = js.replace(
        """        /* mark the current page in the nav */
        var here = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
        header.querySelectorAll('.emrose-main-menu a[href]').forEach(function (a) {
            var target = (a.getAttribute('href') || '').split('/').pop().split('#')[0].toLowerCase();
            if (target && target === here) {
                a.classList.add('is-current');
                a.setAttribute('aria-current', 'page');
            }
        });""",
        """        var here = pathNorm(location.pathname);
        header.querySelectorAll('.emrose-main-menu a[href]').forEach(function (a) {
            var target = pathNorm(a.getAttribute('href'));
            if (target === here || (here !== '/' && target !== '/' && here.indexOf(target) === 0 && (here.length === target.length || here.charAt(target.length) === '/'))) {
                a.classList.add('is-current');
                a.setAttribute('aria-current', 'page');
            }
        });""",
    )
    old_reveals = """    function initReveals() {
        var items = document.querySelectorAll('.reveal');
        if (!items.length) return;

        /* Enable CSS reveal animations now that JS is available */
        document.documentElement.classList.add('js-reveal-init');

        if (reduceMotion || !('IntersectionObserver' in window)) {
            items.forEach(function (el) { el.classList.add('is-visible'); });
            return;
        }

        var io = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (!entry.isIntersecting) return;
                entry.target.classList.add('is-visible');
                io.unobserve(entry.target);
            });
        }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

        items.forEach(function (el) { io.observe(el); });
    }"""
    new_reveals = """    function initReveals() {
        var items = document.querySelectorAll('.reveal');
        if (!items.length) return;

        if (reduceMotion) {
            items.forEach(function (el) { el.classList.add('is-visible'); });
            return;
        }

        if (typeof gsap !== 'undefined') {
            if (typeof ScrollTrigger !== 'undefined') {
                gsap.registerPlugin(ScrollTrigger);
            }
            items.forEach(function (el) {
                var from = { autoAlpha: 0, y: 30 };
                if (el.classList.contains('reveal--fade')) { from.y = 0; }
                if (el.classList.contains('reveal--left')) { from.y = 0; from.x = -30; }
                if (el.classList.contains('reveal--right')) { from.y = 0; from.x = 30; }
                if (el.classList.contains('reveal--zoom')) { from.y = 0; from.scale = 0.95; }
                var dur = 1.25;
                if (el.classList.contains('reveal--fast')) dur = 0.75;
                if (el.classList.contains('reveal--slow')) dur = 2;
                var delay = 0;
                var parent = el.parentElement;
                if (parent && parent.classList.contains('reveal-stagger')) {
                    var kids = Array.prototype.filter.call(parent.children, function (c) {
                        return c.classList.contains('reveal');
                    });
                    var idx = kids.indexOf(el);
                    if (idx > -1) delay = idx * 0.1;
                }
                gsap.fromTo(el, from, {
                    autoAlpha: 1,
                    x: 0,
                    y: 0,
                    scale: 1,
                    duration: dur,
                    delay: delay,
                    ease: 'power2.out',
                    scrollTrigger: { trigger: el, start: 'top 88%', once: true }
                });
            });
            return;
        }

        document.documentElement.classList.add('js-reveal-init');
        if (!('IntersectionObserver' in window)) {
            items.forEach(function (el) { el.classList.add('is-visible'); });
            return;
        }
        var io = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (!entry.isIntersecting) return;
                entry.target.classList.add('is-visible');
                io.unobserve(entry.target);
            });
        }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
        items.forEach(function (el) { io.observe(el); });
    }"""
    if old_reveals not in js:
        raise SystemExit("initReveals block not found")
    dest.write_text(js.replace(old_reveals, new_reveals), encoding="utf-8")
    print(f"  site-wp.js  {dest.stat().st_size} bytes")


def main() -> None:
    if OUT.exists():
        for child in OUT.iterdir():
            if child.name in ("emrose-wp.css", "vendor"):
                continue
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()
    PAGES.mkdir(parents=True, exist_ok=True)

    index = rewrite((REF / "index.html").read_text(encoding="utf-8"))
    write(OUT / "header.html", first_tag(index, "header"))
    write(OUT / "footer.html", first_tag(index, "footer"))

    page_specs = [
        {"title": "Home", "slug": "home", "src": REF / "index.html", "front": True, "parent": None},
        {"title": "About Us", "slug": "about-us", "src": REF / "about-us.html", "front": False, "parent": None},
        {"title": "Career Corner", "slug": "career-corner", "src": REF / "career-corner.html", "front": False, "parent": None},
        {"title": "Projects", "slug": "projects", "src": REF / "projects.html", "front": False, "parent": None},
        {"title": "Services", "slug": "services", "src": REF / "services.html", "front": False, "parent": None},
        {"title": "Shop", "slug": "shop", "src": REF / "shop.html", "front": False, "parent": None},
        {"title": "Contact Us", "slug": "contact", "src": REF / "contact.html", "front": False, "parent": None},
        {"title": "Terms and Conditions", "slug": "terms-and-conditions", "src": REF / "terms-and-conditions.html", "front": False, "parent": None},
        {"title": "Privacy Policy", "slug": "privacy-policy", "src": REF / "privacy-policy.html", "front": False, "parent": None},
        {"title": "Cart", "slug": "cart", "src": EMROSE / "cart.html", "front": False, "parent": None},
        {"title": "North Facing Residential Plan", "slug": "north-facing-residential-plan", "src": EMROSE / "product" / "north-facing-residential-plan.html", "front": False, "parent": "product"},
        {"title": "South Facing Residential Plan", "slug": "south-facing-residential-plan", "src": EMROSE / "product" / "south-facing-residential-plan.html", "front": False, "parent": "product"},
        {"title": "West Facing Residential Plan", "slug": "west-facing-residential-plan", "src": EMROSE / "product" / "west-facing-residential-plan.html", "front": False, "parent": "product"},
        {"title": "East Facing Residential Plan", "slug": "east-facing-residential-plan", "src": EMROSE / "product" / "east-facing-residential-plan.html", "front": False, "parent": "product"},
        {"title": "First Floor Residential Plan", "slug": "first-floor-residential-plan", "src": EMROSE / "product" / "first-floor-residential-plan.html", "front": False, "parent": "product"},
    ]

    manifest_pages = []
    for spec in page_specs:
        fragment = page_html(spec["src"].read_text(encoding="utf-8"))
        rel = f"pages/{spec['slug']}.html"
        write(PAGES / f"{spec['slug']}.html", fragment)
        manifest_pages.append(
            {
                "title": spec["title"],
                "slug": spec["slug"],
                "file": rel,
                "front": spec["front"],
                "parent": spec["parent"],
            }
        )

    write(
        OUT / "head.html",
        """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:ital,wght@0,300..800;1,300..800&family=Montserrat:ital,wght@0,300..800;1,300..800&display=swap" rel="stylesheet">
<link rel="icon" href="/wp-content/uploads/emrose-ref/assets/img/Emrose-E-World-Logo-Final-scaled-e1772373098355-150x150.png">
<link rel="stylesheet" href="/wp-content/uploads/emrose-ref/assets/css/site.css">
<link rel="stylesheet" href="/wp-content/uploads/emrose-ref/wp/emrose-wp.css">
""",
    )
    write(
        OUT / "footer-scripts.html",
        """<script src="/wp-content/uploads/emrose-ref/wp/vendor/gsap.min.js"></script>
<script src="/wp-content/uploads/emrose-ref/wp/vendor/ScrollTrigger.min.js"></script>
<script src="/wp-content/uploads/emrose-ref/wp/site-wp.js"></script>
""",
    )

    patch_js(REF / "assets" / "js" / "site.js", OUT / "site-wp.js")

    write(
        OUT / "manifest.json",
        json.dumps(
            {
                "header": {"title": "EMROSE — Header", "file": "header.html"},
                "footer": {"title": "EMROSE — Footer", "file": "footer.html"},
                "snippets": [
                    {"title": "EMROSE — Head Assets", "location": "elementor_head", "file": "head.html", "priority": 1},
                    {"title": "EMROSE — Footer Scripts", "location": "elementor_body_end", "file": "footer-scripts.html", "priority": 1},
                ],
                "pages": manifest_pages,
            },
            indent=2,
        ),
    )
    print("done")


if __name__ == "__main__":
    main()
