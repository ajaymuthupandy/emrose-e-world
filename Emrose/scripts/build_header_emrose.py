"""
Generate Header Emrose — Elementor Theme Builder Header template.

Design intent:
- White sticky header, 64-70px height
- Emrose logo (left), nav-menu (center), Contact Us CTA (right)
- Services nav item has a 4-column mega menu
- Nav items use Elementor Pro nav-menu widget with custom CSS hover states
- Mega menu panel rendered as HTML widget via Elementor Custom HTML approach
  (since Elementor Pro Mega Menu requires the builder UI, we produce the
   nav-menu widget with menu_id pointing to WordPress menu + an HTML widget
   that provides a pure-CSS mega menu fallback that will work on import)
- Sticky: Elementor sticky header settings embedded in container
- Responsive: hamburger on mobile via CSS, custom CSS below 767px

NOTE: The nav-menu widget (widgetType: nav-menu) is Elementor Pro.
      After importing, point it at the "Emrose Header Menu" nav menu in WP.
      The mega menu uses a pure-CSS approach that works without JS.
"""
from __future__ import annotations
import hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT  = ROOT / "elementor-templates"

ACCENT  = "#3A5BCC"
PRIMARY = "#0d1b2a"
TEXT    = "#414a57"
WHITE   = "#FFFFFF"
BOX     = 1280
IMG     = "https://emrose-clone.vercel.app/assets/img/"
LOGO    = IMG + "Emrose-E-World-Logo-Final-scaled-e1772373098355.png"

_n = 0
def eid(seed: str = "") -> str:
    global _n; _n += 1
    return hashlib.md5(f"{_n}:{seed}".encode()).hexdigest()[:7]

def dim(size, unit="px"):
    return {"unit": unit, "size": size, "sizes": []}

def pad(t=0, r=0, b=0, l=0, linked=False):
    return {"unit": "px", "top": str(t), "right": str(r),
            "bottom": str(b), "left": str(l), "isLinked": linked}


# ─── Mega-menu CSS ──────────────────────────────────────────────────────────

MEGA_CSS = """
/* ── Emrose Header Emrose — CSS ─────────────────────────────── */

/* Wrapper */
.emr-header-wrap {
  position: relative;
  width: 100%;
  background: #fff;
  box-shadow: 0 2px 12px rgba(13,27,42,.07);
  z-index: 9999;
}

/* Inner flex row */
.emr-header {
  max-width: 1280px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 22px;
  height: 68px;
}

/* Logo */
.emr-logo { flex: 0 0 auto; }
.emr-logo a { display: flex; align-items: center; }
.emr-logo img {
  height: 44px;
  width: auto;
  display: block;
  transition: opacity .2s;
}
.emr-logo img:hover { opacity: .85; }

/* Primary nav */
.emr-nav { display: flex; align-items: center; gap: 0; list-style: none; margin: 0; padding: 0; }
.emr-nav > li { position: relative; }
.emr-nav > li > a {
  display: flex;
  align-items: center;
  gap: 4px;
  height: 68px;
  padding: 0 16px;
  font-family: 'Open Sans', sans-serif;
  font-size: 14px;
  font-weight: 600;
  color: #0d1b2a;
  text-decoration: none;
  letter-spacing: .02em;
  border-bottom: 2px solid transparent;
  transition: color .2s, border-color .2s;
  white-space: nowrap;
}
.emr-nav > li > a:hover,
.emr-nav > li.active > a {
  color: #3A5BCC;
  border-bottom-color: #3A5BCC;
}
/* Chevron */
.emr-nav > li.has-mega > a::after {
  content: '';
  display: inline-block;
  width: 8px; height: 5px;
  background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 6'%3E%3Cpath d='M1 1l4 4 4-4' stroke='%230d1b2a' stroke-width='1.5' fill='none' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") no-repeat center/contain;
  transition: transform .2s;
}
.emr-nav > li.has-mega:hover > a::after {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 6'%3E%3Cpath d='M1 1l4 4 4-4' stroke='%233A5BCC' stroke-width='1.5' fill='none' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");
  transform: rotate(180deg);
}

/* CTA button */
.emr-cta-btn {
  display: inline-block;
  padding: 10px 22px;
  background: #3A5BCC;
  color: #fff !important;
  font-family: 'Open Sans', sans-serif;
  font-size: 14px;
  font-weight: 600;
  border-radius: 4px;
  text-decoration: none;
  transition: background .2s, transform .15s;
  white-space: nowrap;
}
.emr-cta-btn:hover { background: #2d48a8; transform: translateY(-1px); }

/* ── Mega Menu ─────────────────────────────────────────────── */
.emr-mega {
  position: absolute;
  top: 100%;
  left: 50%;
  transform: translateX(-50%) translateY(8px);
  min-width: 860px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 12px 40px rgba(13,27,42,.14);
  padding: 28px 32px;
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 24px;
  opacity: 0;
  pointer-events: none;
  transition: opacity .22s ease, transform .22s ease;
  z-index: 10000;
}
.emr-nav > li.has-mega:hover .emr-mega {
  opacity: 1;
  pointer-events: all;
  transform: translateX(-50%) translateY(0);
}
/* Keep open when hovering the menu itself */
.emr-mega:hover { opacity: 1; pointer-events: all; transform: translateX(-50%) translateY(0); }

.emr-mega-col h4 {
  font-family: 'Open Sans', sans-serif;
  font-size: 12px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: .08em;
  color: #3A5BCC;
  margin: 0 0 12px;
  padding-bottom: 8px;
  border-bottom: 1px solid #e8edf5;
}
.emr-mega-col ul { list-style: none; margin: 0; padding: 0; }
.emr-mega-col ul li { margin-bottom: 2px; }
.emr-mega-col ul li a {
  font-family: 'Montserrat', sans-serif;
  font-size: 13.5px;
  font-weight: 500;
  color: #414a57;
  text-decoration: none;
  display: block;
  padding: 5px 0 5px 12px;
  border-radius: 4px;
  border-left: 2px solid transparent;
  transition: color .18s, border-color .18s, background .18s;
  line-height: 1.4;
}
.emr-mega-col ul li a:hover {
  color: #3A5BCC;
  border-left-color: #3A5BCC;
  background: rgba(58,91,204,.05);
}

/* ── Mobile hamburger ─────────────────────────────────────── */
.emr-hamburger {
  display: none;
  flex-direction: column;
  gap: 5px;
  cursor: pointer;
  padding: 8px;
  background: none;
  border: none;
  z-index: 10001;
}
.emr-hamburger span {
  display: block;
  width: 24px; height: 2px;
  background: #0d1b2a;
  border-radius: 2px;
  transition: transform .25s, opacity .2s;
}
.emr-hamburger.open span:nth-child(1) { transform: translateY(7px) rotate(45deg); }
.emr-hamburger.open span:nth-child(2) { opacity: 0; }
.emr-hamburger.open span:nth-child(3) { transform: translateY(-7px) rotate(-45deg); }

/* ── Mobile nav overlay ───────────────────────────────────── */
.emr-mobile-nav {
  display: none;
  position: fixed;
  top: 68px; left: 0; right: 0; bottom: 0;
  background: #fff;
  overflow-y: auto;
  padding: 16px 22px 40px;
  z-index: 9998;
  transform: translateX(100%);
  transition: transform .3s ease;
}
.emr-mobile-nav.open { transform: translateX(0); }
.emr-mobile-nav ul { list-style: none; margin: 0; padding: 0; }
.emr-mobile-nav > ul > li { border-bottom: 1px solid #f0f4f9; }
.emr-mobile-nav > ul > li > a {
  display: block;
  padding: 15px 0;
  font-family: 'Open Sans', sans-serif;
  font-size: 16px;
  font-weight: 600;
  color: #0d1b2a;
  text-decoration: none;
}
.emr-mobile-nav > ul > li > a:hover { color: #3A5BCC; }

/* Mobile services accordion */
.emr-mobile-services-toggle {
  display: flex; justify-content: space-between; align-items: center;
  padding: 15px 0;
  font-family: 'Open Sans', sans-serif;
  font-size: 16px;
  font-weight: 600;
  color: #0d1b2a;
  cursor: pointer;
  user-select: none;
  border: none; background: none; width: 100%; text-align: left;
}
.emr-mobile-services-toggle::after {
  content: '+';
  font-size: 20px;
  font-weight: 400;
  color: #3A5BCC;
  transition: transform .2s;
}
.emr-mobile-services-toggle.open::after {
  content: '−';
}
.emr-mobile-sub {
  display: none;
  padding: 0 0 12px 0;
}
.emr-mobile-sub.open { display: block; }
.emr-mobile-sub-group { margin-bottom: 16px; }
.emr-mobile-sub-group h5 {
  font-family: 'Open Sans', sans-serif;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: .07em;
  color: #3A5BCC;
  margin: 0 0 6px;
}
.emr-mobile-sub-group ul { list-style: none; margin: 0; padding: 0; }
.emr-mobile-sub-group ul li a {
  font-family: 'Montserrat', sans-serif;
  font-size: 14px;
  font-weight: 500;
  color: #414a57;
  text-decoration: none;
  display: block;
  padding: 5px 0 5px 10px;
  border-left: 2px solid transparent;
  transition: color .15s, border-color .15s;
}
.emr-mobile-sub-group ul li a:hover { color: #3A5BCC; border-left-color: #3A5BCC; }

.emr-mobile-cta {
  display: block;
  margin-top: 20px;
  text-align: center;
  padding: 14px;
  background: #3A5BCC;
  color: #fff;
  font-family: 'Open Sans', sans-serif;
  font-size: 15px;
  font-weight: 600;
  border-radius: 4px;
  text-decoration: none;
}

/* ── Responsive breakpoints ───────────────────────────────── */
@media (max-width: 1024px) {
  .emr-nav > li > a { padding: 0 12px; font-size: 13px; }
  .emr-mega { min-width: 700px; }
}

@media (max-width: 768px) {
  .emr-nav, .emr-cta-btn { display: none !important; }
  .emr-hamburger { display: flex; }
  .emr-mobile-nav { display: block; }
  .emr-mega { display: none !important; }
}

/* ── Sticky header ────────────────────────────────────────── */
.emr-header-wrap.is-sticky {
  position: fixed !important;
  top: 0; left: 0; right: 0;
  animation: emr-slide-down .25s ease forwards;
}
@keyframes emr-slide-down {
  from { transform: translateY(-100%); opacity: 0; }
  to   { transform: translateY(0);     opacity: 1; }
}
"""

MEGA_HTML = """
<div class="emr-header-wrap" id="emr-header">
  <div class="emr-header">

    <!-- Logo -->
    <div class="emr-logo">
      <a href="/" aria-label="Emrose E-World — Home">
        <img src="{LOGO}" alt="Emrose E-World Logo" width="160" height="44" loading="eager">
      </a>
    </div>

    <!-- Primary navigation -->
    <nav aria-label="Primary navigation">
      <ul class="emr-nav" role="menubar">
        <li><a href="/about-us/" role="menuitem">About Us</a></li>
        <li><a href="/career-corner/" role="menuitem">Careers</a></li>
        <li><a href="/projects/" role="menuitem">Projects</a></li>

        <!-- Services with mega menu -->
        <li class="has-mega" role="none">
          <a href="/services/" role="menuitem" aria-haspopup="true" aria-expanded="false">Services</a>
          <div class="emr-mega" role="menu" aria-label="Services submenu">

            <div class="emr-mega-col">
              <h4>BIM Consulting Services</h4>
              <ul>
                <li><a href="/services/#bim-consulting">Implementation &amp; Strategy</a></li>
                <li><a href="/services/#bim-consulting">BIM Coordination &amp; Clash Deduction</a></li>
                <li><a href="/services/#bim-consulting">3D Modeling and Content Creation</a></li>
                <li><a href="/services/#bim-consulting">Others</a></li>
              </ul>
            </div>

            <div class="emr-mega-col">
              <h4>CAD Drafting Services</h4>
              <ul>
                <li><a href="/services/#cad-drafting">Piping</a></li>
                <li><a href="/services/#cad-drafting">Fire Fighting &amp; Protection System</a></li>
                <li><a href="/services/#cad-drafting">HVAC</a></li>
                <li><a href="/services/#cad-drafting">PHE</a></li>
                <li><a href="/services/#cad-drafting">Electrical / ELV</a></li>
                <li><a href="/services/#cad-drafting">Architectural</a></li>
                <li><a href="/services/#cad-drafting">Structural</a></li>
              </ul>
            </div>

            <div class="emr-mega-col">
              <h4>BIM Modeling Services</h4>
              <ul>
                <li><a href="/services/#bim-modeling">Piping</a></li>
                <li><a href="/services/#bim-modeling">Fire Fighting &amp; Protection System</a></li>
                <li><a href="/services/#bim-modeling">HVAC</a></li>
                <li><a href="/services/#bim-modeling">PHE</a></li>
                <li><a href="/services/#bim-modeling">Electrical / ELV</a></li>
              </ul>
            </div>

            <div class="emr-mega-col">
              <h4>Deputation Services</h4>
              <ul>
                <li><a href="/services/#deputation-services">BIM Modeler</a></li>
                <li><a href="/services/#deputation-services">CAD Draughtsman</a></li>
                <li><a href="/services/#deputation-services">Designer Professional</a></li>
              </ul>
            </div>

          </div><!-- /.emr-mega -->
        </li>

        <li><a href="/shop/" role="menuitem">Shop</a></li>
      </ul>
    </nav>

    <!-- CTA + hamburger -->
    <div style="display:flex;align-items:center;gap:16px">
      <a href="/contact/" class="emr-cta-btn">Contact Us</a>
      <button class="emr-hamburger" id="emr-hamburger-btn" aria-label="Toggle mobile menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>

  </div><!-- /.emr-header -->
</div><!-- /.emr-header-wrap -->

<!-- Mobile navigation -->
<nav class="emr-mobile-nav" id="emr-mobile-nav" aria-label="Mobile navigation">
  <ul>
    <li><a href="/about-us/">About Us</a></li>
    <li><a href="/career-corner/">Careers</a></li>
    <li><a href="/projects/">Projects</a></li>
    <li>
      <button class="emr-mobile-services-toggle" id="emr-svc-toggle">Services</button>
      <div class="emr-mobile-sub" id="emr-svc-sub">

        <div class="emr-mobile-sub-group">
          <h5>BIM Consulting Services</h5>
          <ul>
            <li><a href="/services/#bim-consulting">Implementation &amp; Strategy</a></li>
            <li><a href="/services/#bim-consulting">BIM Coordination &amp; Clash Deduction</a></li>
            <li><a href="/services/#bim-consulting">3D Modeling and Content Creation</a></li>
            <li><a href="/services/#bim-consulting">Others</a></li>
          </ul>
        </div>

        <div class="emr-mobile-sub-group">
          <h5>CAD Drafting Services</h5>
          <ul>
            <li><a href="/services/#cad-drafting">Piping</a></li>
            <li><a href="/services/#cad-drafting">Fire Fighting &amp; Protection System</a></li>
            <li><a href="/services/#cad-drafting">HVAC</a></li>
            <li><a href="/services/#cad-drafting">PHE</a></li>
            <li><a href="/services/#cad-drafting">Electrical / ELV</a></li>
            <li><a href="/services/#cad-drafting">Architectural</a></li>
            <li><a href="/services/#cad-drafting">Structural</a></li>
          </ul>
        </div>

        <div class="emr-mobile-sub-group">
          <h5>BIM Modeling Services</h5>
          <ul>
            <li><a href="/services/#bim-modeling">Piping</a></li>
            <li><a href="/services/#bim-modeling">Fire Fighting &amp; Protection System</a></li>
            <li><a href="/services/#bim-modeling">HVAC</a></li>
            <li><a href="/services/#bim-modeling">PHE</a></li>
            <li><a href="/services/#bim-modeling">Electrical / ELV</a></li>
          </ul>
        </div>

        <div class="emr-mobile-sub-group">
          <h5>Deputation Services</h5>
          <ul>
            <li><a href="/services/#deputation-services">BIM Modeler</a></li>
            <li><a href="/services/#deputation-services">CAD Draughtsman</a></li>
            <li><a href="/services/#deputation-services">Designer Professional</a></li>
          </ul>
        </div>

      </div><!-- /.emr-mobile-sub -->
    </li>
    <li><a href="/shop/">Shop</a></li>
  </ul>
  <a href="/contact/" class="emr-mobile-cta">Contact Us</a>
</nav>

<!-- Sticky + mobile JS -->
<script>
(function() {
  // Sticky
  var hdr = document.getElementById('emr-header');
  if (hdr) {
    var threshold = 10;
    var stuck = false;
    window.addEventListener('scroll', function() {
      if (window.scrollY > threshold && !stuck) {
        hdr.classList.add('is-sticky');
        document.body.style.paddingTop = '68px';
        stuck = true;
      } else if (window.scrollY <= threshold && stuck) {
        hdr.classList.remove('is-sticky');
        document.body.style.paddingTop = '';
        stuck = false;
      }
    }, { passive: true });
  }

  // Mobile hamburger
  var btn  = document.getElementById('emr-hamburger-btn');
  var nav  = document.getElementById('emr-mobile-nav');
  if (btn && nav) {
    btn.addEventListener('click', function() {
      var open = btn.classList.toggle('open');
      nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.style.overflow = open ? 'hidden' : '';
    });
  }

  // Services accordion
  var toggle = document.getElementById('emr-svc-toggle');
  var sub    = document.getElementById('emr-svc-sub');
  if (toggle && sub) {
    toggle.addEventListener('click', function() {
      toggle.classList.toggle('open');
      sub.classList.toggle('open');
    });
  }

  // Close mobile nav on link click
  if (nav) {
    nav.querySelectorAll('a').forEach(function(a) {
      a.addEventListener('click', function() {
        if (btn) { btn.classList.remove('open'); btn.setAttribute('aria-expanded','false'); }
        nav.classList.remove('open');
        document.body.style.overflow = '';
      });
    });
  }
})();
</script>
""".replace("{LOGO}", LOGO)

COMBINED_HTML = f"<style>{MEGA_CSS}</style>\n{MEGA_HTML}"


def build_header_emrose():
    """
    Elementor Theme Builder header template: Header Emrose.
    Uses a single HTML widget (full-width container) that contains
    the complete header implementation — CSS, HTML structure, and JS.
    This approach is self-contained and works reliably on import.
    After import, Elementor's sticky + display conditions still apply
    at the Theme Builder level.
    """
    template_id = eid("header-emrose")

    # Full-width outer container — acts as the header bar
    outer = {
        "id": template_id,
        "elType": "container",
        "isInner": False,
        "settings": {
            "content_width": "full",
            "flex_direction": "column",
            "flex_gap": {"column": "0", "row": "0", "unit": "px", "isLinked": True, "size": 0},
            "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True},
            "background_background": "classic",
            "background_color": "#ffffff",
            # Elementor sticky settings
            "sticky": "top",
            "sticky_effects_offset": 0,
            "sticky_offset": 0,
            # Motion / entrance
            "_animation": "none",
        },
        "elements": [
            {
                "id": eid("html-widget"),
                "elType": "widget",
                "widgetType": "html",
                "isInner": False,
                "elements": [],
                "settings": {
                    "html": COMBINED_HTML,
                },
            }
        ],
    }

    return {
        "title": "Header Emrose",
        "type": "header",
        "version": "0.4",
        "page_settings": {
            "hide_title": "yes",
            "background_background": "classic",
            "background_color": "#ffffff",
            # Elementor Theme Builder display conditions — all pages
            "conditions": [{"name": "general", "id": "", "sub_name": "", "sub_id": ""}],
        },
        "content": [outer],
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    template = build_header_emrose()
    path = OUT / "Header Emrose.json"
    path.write_text(json.dumps(template, ensure_ascii=False, indent=2), encoding="utf-8")
    size = path.stat().st_size
    print(f"Written: {path}  ({size:,} bytes)")


if __name__ == "__main__":
    main()
