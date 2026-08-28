"""Build Elementor-importable JSON templates from the Emrose clone pages."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "elementor-templates"
IMG = "https://emrose-clone.vercel.app/assets/img/"
ACCENT = "#3A5BCC"
PRIMARY = "#000000"
TEXT = "#414a57"
MUTED = "#55606f"
WHITE = "#FFFFFF"
BOX = 1280
FONT_H = "Open Sans"
FONT_B = "Montserrat"

_n = 0


def eid(seed: str = "") -> str:
    global _n
    _n += 1
    return hashlib.md5(f"{_n}:{seed}".encode()).hexdigest()[:7]


def dim(size, unit="px"):
    return {"unit": unit, "size": size, "sizes": []}


def pad(t=0, r=0, b=0, l=0, linked=False):
    return {
        "unit": "px",
        "top": str(t),
        "right": str(r),
        "bottom": str(b),
        "left": str(l),
        "isLinked": linked,
    }


def gap(n=20):
    return {"column": str(n), "row": str(n), "unit": "px", "isLinked": True, "size": n}


def radius(n=4):
    return {"unit": "px", "top": str(n), "right": str(n), "bottom": str(n), "left": str(n), "isLinked": True}


def width_pct(n):
    return {"unit": "%", "size": n, "sizes": []}


def container(elements, *, inner=False, direction="column", settings=None):
    s = {
        "content_width": "boxed",
        "boxed_width": dim(BOX),
        "flex_direction": direction,
        "flex_gap": gap(20),
        "padding": pad(80, 22, 80, 22),
    }
    if settings:
        s.update(settings)
    return {
        "id": eid("c"),
        "elType": "container",
        "isInner": inner,
        "settings": s,
        "elements": elements,
    }


def inner(elements, *, direction="column", w=None, settings=None):
    s = {
        "content_width": "full",
        "flex_direction": direction,
        "flex_gap": gap(16),
        "padding": pad(0, 0, 0, 0, True),
    }
    if w is not None:
        s["width"] = width_pct(w)
    if settings:
        s.update(settings)
    return container(elements, inner=True, direction=direction, settings=s)


def heading(title, size="h2", *, align="left", color=PRIMARY, font_size=None, family=None, weight="700"):
    family = family or (FONT_H if size in ("h1", "h2", "h3") else FONT_B)
    st = {
        "title": title,
        "header_size": size,
        "align": align,
        "title_color": color,
        "typography_typography": "custom",
        "typography_font_family": family,
        "typography_font_weight": weight,
    }
    if font_size:
        st["typography_font_size"] = dim(font_size)
        st["typography_line_height"] = dim(int(font_size * 1.2))
    return {
        "id": eid("h"),
        "elType": "widget",
        "widgetType": "heading",
        "elements": [],
        "settings": st,
    }


def text(html, *, color=TEXT, align="left", size=18, line=32):
    return {
        "id": eid("t"),
        "elType": "widget",
        "widgetType": "text-editor",
        "elements": [],
        "settings": {
            "editor": html,
            "align": align,
            "text_color": color,
            "typography_typography": "custom",
            "typography_font_family": FONT_B,
            "typography_font_size": dim(size),
            "typography_line_height": dim(line),
        },
    }


def image(src, alt="", *, radius_px=4):
    return {
        "id": eid("i"),
        "elType": "widget",
        "widgetType": "image",
        "elements": [],
        "settings": {
            "image": {"url": src, "id": "", "alt": alt, "source": "url", "size": ""},
            "image_size": "full",
            "align": "center",
            "image_border_radius": radius(radius_px),
        },
    }


def button(label, url="#", *, variant="solid", align="left"):
    if variant == "light":
        bg, fg, border = WHITE, PRIMARY, WHITE
    elif variant == "ghost":
        bg, fg, border = "transparent", ACCENT, ACCENT
    else:
        bg, fg, border = ACCENT, WHITE, ACCENT
    st = {
        "text": label,
        "link": {"url": url, "is_external": "", "nofollow": ""},
        "align": align,
        "background_color": bg,
        "hover_color": WHITE if variant != "light" else PRIMARY,
        "button_text_color": fg,
        "typography_typography": "custom",
        "typography_font_family": FONT_H,
        "typography_font_size": dim(14),
        "typography_font_weight": "500",
        "border_radius": radius(4),
        "button_padding": pad(12, 24, 12, 24),
        "border_border": "solid",
        "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
        "border_color": border,
    }
    return {
        "id": eid("b"),
        "elType": "widget",
        "widgetType": "button",
        "elements": [],
        "settings": st,
    }


def icon_list(items, icon="fas fa-check"):
    return {
        "id": eid("il"),
        "elType": "widget",
        "widgetType": "icon-list",
        "elements": [],
        "settings": {
            "icon_list": [
                {
                    "_id": eid("ili"),
                    "text": item,
                    "selected_icon": {"value": icon, "library": "fa-solid"},
                }
                for item in items
            ],
            "icon_color": ACCENT,
            "text_color": TEXT,
            "typography_typography": "custom",
            "typography_font_family": FONT_B,
            "typography_font_size": dim(16),
            "icon_size": dim(14),
        },
    }


def html_widget(html):
    return {
        "id": eid("html"),
        "elType": "widget",
        "widgetType": "html",
        "elements": [],
        "settings": {"html": html},
    }


def icon_box(title, desc, icon="fas fa-check"):
    return {
        "id": eid("ib"),
        "elType": "widget",
        "widgetType": "icon-box",
        "elements": [],
        "settings": {
            "selected_icon": {"value": icon, "library": "fa-solid"},
            "title_text": title,
            "description_text": desc,
            "title_color": PRIMARY,
            "description_color": TEXT,
            "primary_color": ACCENT,
            "position": "top",
            "title_size": "h5",
            "title_typography_typography": "custom",
            "title_typography_font_family": FONT_B,
            "title_typography_font_weight": "700",
        },
    }


def spacer(px=20):
    return {
        "id": eid("sp"),
        "elType": "widget",
        "widgetType": "spacer",
        "elements": [],
        "settings": {"space": dim(px)},
    }


def card(img, title, desc=None, *, w=23, radius_px=4):
    kids = [image(IMG + img if not str(img).startswith("http") else img, title, radius_px=0)]
    body = [heading(title, "h5", font_size=20)]
    if desc:
        body.append(text(f"<p>{desc}</p>", size=16, line=26))
    kids.append(inner(body, settings={"padding": pad(16, 16, 20, 16)}))
    return inner(
        kids,
        w=w,
        settings={
            "background_background": "classic",
            "background_color": WHITE,
            "border_border": "solid",
            "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
            "border_color": "#e8edf5",
            "border_radius": radius(radius_px),
            "overflow": "hidden",
            "flex_gap": gap(0),
        },
    )


def hero_section(title, subtitle=None, *, image_file=None, cta=None, min_vh=80, overlay=0.55, h1_size=56):
    kids = [heading(title, "h1", color=WHITE, font_size=h1_size)]
    if subtitle:
        kids.append(text(f"<p>{subtitle}</p>", color="#FFFCFC", size=20, line=28))
    if cta:
        kids.append(button(cta[0], cta[1], variant="light"))
    settings = {
        "content_width": "full",
        "flex_direction": "column",
        "flex_justify_content": "center",
        "flex_align_items": "flex-start",
        "min_height": dim(min_vh, "vh"),
        "padding": pad(120, 22, 80, 22),
        "background_background": "classic",
        "background_color": "#101722",
        "background_overlay_background": "classic",
        "background_overlay_color": "#000000",
        "background_overlay_opacity": dim(overlay),
    }
    if image_file:
        settings["background_image"] = {
            "url": IMG + image_file if not image_file.startswith("http") else image_file,
            "id": "",
            "source": "url",
            "size": "",
            "alt": "",
        }
        settings["background_position"] = "center center"
        settings["background_repeat"] = "no-repeat"
        settings["background_size"] = "cover"
    inner_box = inner(kids, settings={"boxed_width": dim(BOX), "content_width": "boxed", "width": width_pct(100)})
    return container([inner_box], settings=settings)


def section(elements, *, bg=None, padding=(80, 22, 80, 22), direction="column"):
    s = {"padding": pad(*padding)}
    if bg:
        s["background_background"] = "classic"
        s["background_color"] = bg
    return container(elements, direction=direction, settings=s)


def row(children, *, gap_n=28, padding=(0, 0, 0, 0)):
    return inner(
        children,
        direction="row",
        settings={
            "flex_wrap": "wrap",
            "flex_gap": gap(gap_n),
            "width": width_pct(100),
            "padding": pad(*padding),
        },
    )


def p_tags(paragraphs, italic=False, justify=False):
    style = []
    if italic:
        style.append("font-style:italic")
    if justify:
        style.append("text-align:justify")
    attr = f' style="{";".join(style)}"' if style else ""
    return "".join(f"<p{attr}>{p}</p>" for p in paragraphs)


def save(title, content, ttype="page"):
    OUT.mkdir(parents=True, exist_ok=True)
    payload = {
        "title": title,
        "type": ttype,
        "version": "0.4",
        "page_settings": {
            "hide_title": "yes",
            "background_background": "classic",
            "background_color": WHITE,
        },
        "content": content,
    }
    path = OUT / f"{title}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def extract_legal(filename: str) -> str:
    html = (ROOT / filename).read_text(encoding="utf-8")
    m = re.search(r'<div class="legal">(.*?)</div>\s*</div>\s*</section>', html, re.S)
    body = m.group(1).strip() if m else ""
    body = body.replace("privacy-policy.html", "/privacy-policy/")
    body = body.replace("terms-and-conditions.html", "/terms-and-conditions/")
    return body


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

def page_home():
    return [
        hero_section(
            "Welcome to Emrose E-World",
            "At Emrose E-World, our multidisciplinary team of BIM engineers, CAD experts, and accounting professionals deliver accurate, efficient, and sustainable solutions tailored for modern construction and business needs.",
            image_file="Data-Centre-Plant_1200px-3d60931e.jpeg",
            cta=("Learn More", "/about-us/"),
            min_vh=100,
            overlay=0.45,
        )
    ]


def page_about():
    sparks = [
        "BIM Engineering expertise in systems listed for various type of projects that include Hospitals, Commercial buildings, IT Parks, Office spaces, Hotels, Stadiums, Mixed use developments, Malls, Research Laboratories, Convention Centres, Institutional buildings, Residential buildings, Factories, Industries, Airports, Hangars &amp; Metro railways.",
        "We are mainly specialised in Piping &amp; Fire Fighting Systems. Our business is promoted by a visionary, <strong>Mr. Anthony E</strong>, founder of Emrose E-World. With over 15 years of experience in Piping &amp; Fire Fighting systems at L&amp;T Constructions. Having managed complex projects, honed deep technical skills across the MEP sector, driven by a commitment to elevate his technical skills with industry standards he founded Emrose E-World to bring innovation, efficiency and a collaborative spirit to mechanical drafting solutions.",
        "This bio establishes the founder&rsquo;s credibility, experience and the purposeful mission behind his dream business.",
        "We also have a different vertical of business which is wholly into accounting and taxation, which is carried forward in the name of <strong>Arighni E-World</strong>. That is wholly handled by <strong>Ms. Rubini L</strong> who is a B.Com Graduate and discontinued CA, has 10 years experience in the field, also worked under specialized auditors in banking finance and internal auditing. Now handling complete accounting and taxation.",
        "Arighni E-World provides end-to-end bookkeeping, accounting, and tax services tailored for individuals, startups, and established businesses. Backed by experienced professionals, our core mission is to simplify your compliance and empower business growth. We combine deep expertise with responsive, client-friendly support.",
    ]
    bookkeeping = [
        "<strong>Full-Charge Bookkeeping:</strong> Comprehensive management of your business accounts.",
        "<strong>General Ledger &amp; Financial Statements:</strong> Preparation and maintenance of ledgers and statements for accurate financial tracking.",
        "<strong>Accounting System Setup:</strong> Efficient implementation for new businesses.",
        "<strong>Regular Financial Reporting:</strong> Monthly, quarterly, and annual statements.",
        "<strong>Accounts Finalization:</strong> Preparation and finalization from incomplete records.",
        "<strong>Account Reconciliation:</strong> Detailed monthly, quarterly, and annual bank reconciliations.",
    ]
    features = [
        (
            "Financial Reporting",
            [
                "<strong>Annual Financial Statements:</strong> Balance Sheet, Income Statement, Owner Equity Reports, and Cash Flows.",
                "<strong>Sub-Ledgers and Journals:</strong> Maintenance and periodic updates.",
                "<strong>Audit-Ready Schedules:</strong> Preparation of statements and schedules for statutory audit.",
            ],
        ),
        (
            "Tax Planning &amp; Returns",
            [
                "<strong>Tax Planning:</strong> Minimize liability and maximize deductions through sound investment strategies.",
                "<strong>Direct Tax Filing:</strong> Income tax filing for individuals, proprietorships, partnerships, and companies. All account statements and Saral copies provided post-filing.",
                "<strong>Indirect Tax (GST):</strong> Complete GST compliance — timely data verification, filing (GSTR 1, 3B, 2A, 2B), and immediate return delivery.",
                "<strong>Return Preparation:</strong> Income tax returns prepared and filed with complete supporting documentation.",
            ],
        ),
        (
            "Financial Accounting for Loan Processing",
            [
                "<strong>CMA &amp; Projections:</strong> Preparation with multi-year forecasts.",
                "<strong>Bank Documentation:</strong> Request letters, forms, and submissions for banks/NBFCs.",
                "<strong>Stock &amp; Debtor Statements:</strong> Month-on-month and quarter/half-yearly FFR compliance.",
                "<strong>Bank Renewal Support:</strong> Timely reminders and renewal requests.",
            ],
        ),
        (
            "Other Related Registrations &amp; Services",
            [
                "<strong>Company Incorporations:</strong> Fast-track business setup processes.",
                "<strong>MSME Registration:</strong> For micro, small, and medium enterprises.",
                "<strong>GST &amp; TAN Registration:</strong> Seamless, guided process.",
                "<strong>PAN Card Assistance:</strong> End-to-end application support.",
                "<strong>Digital Signature (DSC) Registration.</strong>",
            ],
        ),
    ]
    caps = [
        ("Screenshot-2026-03-24-184218.png", "BIM &amp; CAD Drafting Excellence", "Precise mechanical, electrical and plumbing drawings produced to code and ready for construction."),
        ("Screenshot-2026-03-24-184322.png", "MEP BIM Coordination Solutions", "Clash detection and multi-discipline coordination that resolves conflicts before they reach site."),
        ("tenweb_media_shqegtl7n.webp", "Expert Manpower Consultancy", "Screened BIM Modellers, CAD Draughtsmen and Designers deputed locally in India and abroad."),
        ("Upload-1.jpg", "Accounting &amp; Taxation Services", "End-to-end bookkeeping, GST and income tax compliance for individuals, startups and established businesses."),
    ]
    logos = [
        "image_of_client-removebg-preview.png",
        "Picture1.png",
        "Picture3.png",
        "Picture4.png",
        "Picture5-2.jpg",
        "Picture6-2.jpg",
        "Picture7.png",
        "Picture8-2.jpg",
        "Picture9-2.jpg",
        "Picture10.png",
    ]
    feature_cards = [
        inner(
            [heading(title, "h4", font_size=24), icon_list(items)],
            w=48,
            settings={
                "background_background": "classic",
                "background_color": "#f8fafc",
                "padding": pad(24, 24, 24, 24),
                "border_radius": radius(4),
            },
        )
        for title, items in features
    ]
    return [
        section(
            [
                heading("The Sparks Behind Our Brand"),
                text(p_tags(sparks, italic=True, justify=True)),
                image(IMG + "tenweb_media_sn8aedulg.webp", "Engineering team reviewing MEP drawings"),
            ]
        ),
        section(
            [
                heading("Our Story"),
                text(
                    "<p>Emrose E-World is a professional MEP drafting service provider specializing in precise mechanical, electrical and plumbing CAD drawings. We deliver accurate, code-compliant designs that streamline construction projects across residential, commercial, and industrial sectors. Our experienced team uses the latest tools like AutoCAD MEP and Revit MEP to provide detailed Fire, HVAC, Electrical and PHE layouts, ensuring cost-effective, error-free and timely project delivery. We collaborate closely with architects, structural and consultants to meet specific client needs with seamless BIM integration. Start your project with us for reliable, efficient and customized MEP drafting solutions that enhance project quality and reduce costs.</p>"
                    "<p>Arighni E-World is a specialized accounting and taxation concern empowering startups and MSMEs with tailored financial solutions for growth and compliance. We provide essential services like bookkeeping, GST filings, income tax returns and tax optimization, using tech-driven tools to simplify operations and reduce costs for small businesses. Get in touch with Arighni E-World for affordable, expert support that helps startups and MSMEs navigate regulations and scale efficiently.</p>"
                ),
                image(IMG + "Gemini_Generated_Image_8979pb8979pb8979-scaled.png", "Emrose E-World and Arighni E-World service overview"),
            ]
        ),
        section(
            [
                heading("Accounting &amp; Taxation Services"),
                heading("Bookkeeping &amp; Accounting Services", "h3", font_size=32),
                icon_list(bookkeeping),
                row(feature_cards),
            ]
        ),
        section([row([card(img, title, desc, w=23) for img, title, desc in caps])]),
        section(
            [
                heading("Our Vision", "h3"),
                text("<p>To be the preferred MEP draughting partner known for precision, innovation, and timely delivery that supports sustainable building solutions.</p>"),
            ],
            padding=(40, 22, 40, 22),
        ),
        section(
            [
                heading("Our Mission", "h3"),
                text("<p>To provide accurate and efficient mechanical drafting services that enable contractors and engineers to execute flawless projects, while committing to quality, client satisfaction and continuous improvement in our work.</p>"),
            ],
            padding=(40, 22, 40, 22),
        ),
        section(
            [
                heading("Meet Our Leaders", align="center"),
                text("<p>The driving force behind Emrose E-World&rsquo;s success and innovation.</p>", align="center", color=MUTED),
                row(
                    [
                        inner(
                            [
                                image(IMG + "Emrose-E-World-Logo-Final-scaled-e1772373098355-600x600.png", "Emrose E-World"),
                                heading("Anthony E", "h5", align="center"),
                                text("<p>Proprietor of Emrose E-World</p>", align="center", color=ACCENT, size=16, line=24),
                                text("<p>Leads Emrose E-World with a focus on precision engineering and project delivery.</p>", align="center"),
                            ],
                            w=48,
                            settings={"flex_align_items": "center"},
                        ),
                        inner(
                            [
                                image(IMG + "Arighni-Logo-Final-600x450.png", "Arighni E-World"),
                                heading("Rubini L", "h5", align="center"),
                                text("<p>Proprietrix of Arighni E-World</p>", align="center", color=ACCENT, size=16, line=24),
                                text("<p>Simplifies compliance and empowers business growth with confidence.</p>", align="center"),
                            ],
                            w=48,
                            settings={"flex_align_items": "center"},
                        ),
                    ]
                ),
            ]
        ),
        section(
            [
                heading("Our Core Values", align="center"),
                text(
                    "<p>At Emrose E-World, we prioritize precision in every detail, uphold integrity and transparency, and are dedicated to client satisfaction through continuous technological advancement.</p>",
                    align="center",
                    color=MUTED,
                ),
            ],
            padding=(56, 22, 56, 22),
        ),
        section(
            [
                text("<p style=\"text-align:center;letter-spacing:.08em;text-transform:uppercase;font-weight:700;color:#3A5BCC\">Trusted by Industry Leaders</p>", align="center", color=ACCENT, size=14, line=20),
                heading("Our Valued Clients", align="center"),
                row([inner([image(IMG + logo, "Client logo")], w=18) for logo in logos], gap_n=16),
            ]
        ),
    ]


def page_careers():
    jobs = [
        ("MEP BIM Modeler - Mechanical Fire", "2 to 5 Years", "BIM Department"),
        ("MEP BIM Modeler - Mechanical HVAC", "2 to 5 Years", "BIM Department"),
        ("MEP BIM Modeler - Electrical", "2 to 5 Years", "BIM Department"),
        ("MEP BIM Modeler - Plumbing", "2 to 5 Years", "BIM Department"),
        ("MEP Designer - Mechanical Fire", "3 to 6 Years", "Design Department"),
        ("MEP Designer - Mechanical HVAC", "3 to 6 Years", "Design Department"),
        ("MEP Designer - Electrical", "3 to 6 Years", "Design Department"),
        ("MEP Designer - Plumbing", "3 to 6 Years", "Design Department"),
        ("AutoCAD Draughtsman - Architectural", "1 to 4 Years", "CAD Department"),
        ("AutoCAD Draughtsman - Structural", "1 to 4 Years", "CAD Department"),
        ("AutoCAD Draughtsman - Mechanical Fire", "1 to 4 Years", "CAD Department"),
        ("AutoCAD Draughtsman - Mechanical HVAC", "1 to 4 Years", "CAD Department"),
        ("AutoCAD Draughtsman - Electrical", "1 to 4 Years", "CAD Department"),
        ("AutoCAD Draughtsman - Plumbing", "1 to 4 Years", "CAD Department"),
    ]
    job_cards = [
        inner(
            [
                text(f"<p>Experience: {exp}</p>", color=ACCENT, size=14, line=20),
                heading(title, "h3", font_size=22),
                text("<p>Ahmedabad, Gujarat (On-Site)</p>", color=MUTED, size=15, line=22),
                text(f"<p><strong>Full Time</strong> &middot; {dept}</p>", size=14, line=20),
                button("Apply / More Details", "/contact/"),
            ],
            w=31,
            settings={
                "background_background": "classic",
                "background_color": WHITE,
                "padding": pad(24, 24, 24, 24),
                "border_border": "solid",
                "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
                "border_color": "#e8edf5",
                "border_radius": radius(8),
            },
        )
        for title, exp, dept in jobs
    ]
    return [
        hero_section(
            "Unlock Your Engineering Potential Today",
            "Discover exciting career opportunities in BIM engineering and accounting with Emrose E-World. Our platform connects you with leading projects and streamlines your path to professional growth. Join our team and build the future!",
            image_file="tenweb_media_skziyclvr.webp",
            cta=("Explore Jobs", "#careers-openings"),
            min_vh=55,
            overlay=0.6,
            h1_size=48,
        ),
        section(
            [
                heading("Join Our Dynamic Team"),
                text(
                    "<p>At Emrose E-World, we offer a vibrant and challenging workplace where your technical skills can make a tangible difference. Our projects encompass a wide range of sectors, including hospitals, IT parks, commercial buildings, and large-scale infrastructure projects. This diversity provides our team with unparalleled opportunities for innovation, continuous learning, and professional development.</p>"
                ),
                image(IMG + "tenweb_media_sferamlzc.webp", "Modern office space with engineers collaborating on a project"),
            ]
        ),
        section(
            [
                heading("Discover the benefits of joining Emrose E-World engineering team.", align="center"),
                row(
                    [
                        inner([icon_box("Collaborative Environment", "Join a team where collaboration is key. Share ideas, learn from experts, and contribute to innovative solutions in a supportive atmosphere.", "fas fa-users")], w=31),
                        inner([icon_box("Continuous Training", "Enhance your skills with our continuous training programs. Stay updated with the latest technologies and industry best practices to excel in your role.", "fas fa-graduation-cap")], w=31),
                        inner([icon_box("International Exposure", "Expand your horizons with opportunities for international deputation. Gain valuable experience working on global projects and broaden your professional network.", "fas fa-globe")], w=31),
                    ]
                ),
            ]
        ),
        section(
            [button("Join Our Team", "#careers-openings", align="center")],
            bg="rgba(58, 91, 204, 0.08)",
            padding=(40, 22, 40, 22),
        ),
        section(
            [
                text("<p style=\"text-align:center;letter-spacing:.08em;text-transform:uppercase;font-weight:700;color:#3A5BCC\">Join Our Team</p>", align="center", size=14, line=20),
                heading("Career Opportunities", align="center"),
                text("<p>Explore our current openings and apply for the role that best matches your experience and expertise.</p>", align="center", color=MUTED),
                row(job_cards),
            ],
            bg="#f3f4f6",
        ),
    ]


def page_contact():
    form_html = """
<style>
.emr-form{background:#fff;border:1px solid #e8edf5;border-radius:8px;padding:28px}
.emr-form h3{margin:0 0 18px;font-family:Open Sans,sans-serif}
.emr-form label{display:block;font:600 14px Montserrat,sans-serif;margin:0 0 6px}
.emr-form input,.emr-form textarea{width:100%;box-sizing:border-box;border:1px solid #d5dbe6;border-radius:4px;padding:12px;margin:0 0 14px;font:16px Montserrat,sans-serif}
.emr-form textarea{min-height:140px}
.emr-form button{background:#3A5BCC;color:#fff;border:0;border-radius:4px;padding:12px 24px;font:500 14px Open Sans,sans-serif;cursor:pointer}
.emr-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media(max-width:700px){.emr-grid{grid-template-columns:1fr}}
</style>
<form class="emr-form" action="https://formsubmit.co/gmroseeworld@gmail.com" method="POST">
  <h3>Contact Us</h3>
  <input type="hidden" name="_subject" value="New contact from Emrose E-World website">
  <input type="hidden" name="_captcha" value="false">
  <div class="emr-grid">
    <div><label>Name</label><input type="text" name="name" required></div>
    <div><label>Email</label><input type="email" name="email" required></div>
  </div>
  <label>Phone</label><input type="tel" name="phone">
  <label>Subject</label><input type="text" name="subject">
  <label>Message</label><textarea name="message" required></textarea>
  <button type="submit">Submit</button>
</form>
"""
    map_html = """
<div style="border-radius:8px;overflow:hidden;height:420px">
<iframe title="Emrose E-World office location" src="https://www.google.com/maps?q=No.%2012%2C%20Surapet%20Main%20Road%2C%20Vinayagapuram%2C%20Chennai%20600099&output=embed" width="100%" height="420" style="border:0" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
</div>
"""
    cards = [
        ("fas fa-map-marker-alt", "Our Location", "Come see us at No. 12, Surapet Main Road, Vinayagapuram, Chennai – 600099. We welcome you to discuss your project requirements in person."),
        ("fas fa-phone", "Call Us", "Phone: 7010001861 / 9710539409"),
        ("fas fa-envelope", "Email Us", "Contact us at gmroseeworld@gmail.com or arighnieworld@gmail.com. We are here to help with your engineering and accounting needs."),
    ]
    return [
        hero_section(
            "Contact Us",
            "Talk to our drafting and accounting teams about your next project.",
            image_file="tenweb_media_sfvxy5l1r.webp",
            min_vh=45,
            overlay=0.65,
            h1_size=48,
        ),
        section(
            [
                row(
                    [
                        inner(
                            [icon_box(title, desc, icon)],
                            w=31,
                            settings={
                                "background_background": "classic",
                                "background_color": WHITE,
                                "padding": pad(24, 20, 24, 20),
                                "border_border": "solid",
                                "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
                                "border_color": "#e8edf5",
                                "border_radius": radius(8),
                            },
                        )
                        for icon, title, desc in cards
                    ]
                )
            ]
        ),
        section([html_widget(map_html)], bg="#ECECEC", padding=(56, 22, 56, 22)),
        section(
            [
                row(
                    [
                        inner(
                            [
                                text("<p style=\"letter-spacing:.08em;text-transform:uppercase;font-weight:700;color:#3A5BCC\">Get in touch</p>", color=ACCENT, size=14, line=20),
                                heading("Let&rsquo;s discuss your project"),
                                text("<p>Send us the discipline, scope and programme. We will respond with a practical plan, a delivery schedule and a clear price.</p>"),
                                icon_list(
                                    [
                                        "No. 12, Surapet Main Road, Vinayagapuram, Chennai – 600099",
                                        "7010001861 / 9710539409",
                                        "gmroseeworld@gmail.com · arighnieworld@gmail.com",
                                    ],
                                    "fas fa-circle",
                                ),
                            ],
                            w=48,
                        ),
                        inner([html_widget(form_html)], w=48),
                    ]
                )
            ]
        ),
    ]


def page_services():
    form_html = """
<style>
.emr-form{background:#fff;border:1px solid #e8edf5;border-radius:8px;padding:28px}
.emr-form h3{margin:0 0 18px;font-family:Open Sans,sans-serif}
.emr-form label{display:block;font:600 14px Montserrat,sans-serif;margin:0 0 6px}
.emr-form input,.emr-form textarea{width:100%;box-sizing:border-box;border:1px solid #d5dbe6;border-radius:4px;padding:12px;margin:0 0 14px;font:16px Montserrat,sans-serif}
.emr-form textarea{min-height:120px}
.emr-form button{background:#3A5BCC;color:#fff;border:0;border-radius:4px;padding:12px 24px;cursor:pointer}
.emr-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media(max-width:700px){.emr-grid{grid-template-columns:1fr}}
</style>
<form class="emr-form" action="https://formsubmit.co/gmroseeworld@gmail.com" method="POST">
  <h3>Send us a message</h3>
  <input type="hidden" name="_subject" value="Services enquiry — Emrose E-World">
  <input type="hidden" name="_captcha" value="false">
  <div class="emr-grid">
    <div><label>Name</label><input type="text" name="name" required></div>
    <div><label>Email</label><input type="email" name="email" required></div>
  </div>
  <label>Phone</label><input type="tel" name="phone">
  <label>Message</label><textarea name="message" required></textarea>
  <button type="submit">Submit</button>
</form>
"""
    return [
        section(
            [
                heading("BIM Consulting Services", "h1", font_size=48),
                icon_list(
                    [
                        "Our BIM consulting accelerates project timelines through streamlined planning processes.",
                        "We foster seamless collaboration among all stakeholders, ensuring project coherence.",
                        "Our dedicated support team provides ongoing assistance for technical and strategic challenges.",
                        "We offer adaptable solutions to meet evolving project requirements efficiently.",
                        "With our tailored expertise, we optimize outcomes, delivering precision and value at every stage.",
                    ]
                ),
                image(
                    IMG + "Why-BIM-and-VDC-Are-Essential-for-Subcontractors-in-Large-Scale-MEP-Projects-1170x646.jpg.webp",
                    "BIM and VDC coordination for large-scale MEP projects",
                    radius_px=14,
                ),
            ]
        ),
        section(
            [
                heading("Precision CAD Drafting Services for Diverse Engineering Needs"),
                row(
                    [
                        inner(
                            [
                                icon_list(
                                    [
                                        "Enhanced drafting accuracy minimizes errors and ensures compliance with engineering standards.",
                                        "Rapid project completion reduces delays, saving valuable time and resources.",
                                        "Applicable across various engineering disciplines, offering tailored solutions for each domain.",
                                        "Cost-effective services provide high-quality results within budget constraints.",
                                    ]
                                )
                            ],
                            w=48,
                        ),
                        inner(
                            [
                                row(
                                    [
                                        card("tenweb_media_skbawbrlz.webp", "Structural Integrity in Detail", w=48),
                                        card("arch.webp", "Architectural Drafting Excellence", w=48),
                                    ],
                                    gap_n=16,
                                )
                            ],
                            w=48,
                        ),
                    ]
                ),
            ]
        ),
        section(
            [
                row(
                    [
                        inner(
                            [image(IMG + "Ventilation-Systems-1536x864.jpg.webp", "Ventilation and piping systems", radius_px=14)],
                            w=48,
                        ),
                        inner(
                            [
                                heading("Piping"),
                                text("<p>We specialize in CAD drafting for diverse piping systems, including medical gas, LPG, PNG, diesel, vacuum, and fuel distribution. Our detailed layouts ensure efficient and safe operations.</p>"),
                                icon_list(
                                    [
                                        "Medical Gas",
                                        "Liquefied Petroleum Gas (LPG) storage & distribution system",
                                        "Piped Natural Gas (PNG) distribution system",
                                        "High Speed Diesel (HSD) / Light Diesel oil (LDO) storage & distribution system",
                                        "Waste oil collection & distribution System",
                                        "Central Vacuum Cleaning System",
                                        "Other process liquid and gas, fuel distribution system",
                                    ],
                                    "fas fa-circle",
                                ),
                            ],
                            w=48,
                        ),
                    ]
                )
            ]
        ),
        section(
            [
                row(
                    [
                        card("header-pipes-valve-zone-and-fire-alarm-control-system-at-industrial-plants.webp", "Fire Fighting &amp; Protection System", w=31),
                        card("ductwork-info.webp", "HVAC Solutions", w=31),
                        card("ElectricalELV-scaled-1.jpeg", "Electrical / ELV", w=31),
                    ]
                )
            ],
            padding=(40, 22, 40, 22),
        ),
        section(
            [
                row(
                    [
                        inner(
                            [
                                heading("Fire Fighting &amp; Protection System"),
                                text("<p>We provide complete Fire Fighting Drafting and Design solutions compliant with national and international safety codes.</p>"),
                                icon_list(
                                    [
                                        "External yard hydrant",
                                        "PHE",
                                        "Wet riser system",
                                        "Automatic sprinkler system",
                                        "High & Medium velocity, Deluge water spray system",
                                        "Clean Agent gas suppression system",
                                        "Foam System",
                                        "Water mist System",
                                        "Nitrogen-injection system",
                                        "Water monitors",
                                        "Fire Extinguishers",
                                        "Signages",
                                        "Fire Detection & Alarm system",
                                        "Life Safety",
                                    ],
                                    "fas fa-circle",
                                ),
                            ],
                            w=48,
                        ),
                        inner(
                            [
                                image(
                                    IMG + "header-pipes-valve-zone-and-fire-alarm-control-system-at-industrial-plants.webp",
                                    "Fire alarm control system at an industrial plant",
                                    radius_px=14,
                                )
                            ],
                            w=48,
                        ),
                    ]
                )
            ]
        ),
        section(
            [
                heading("Integrated MEP BIM Services for Streamlined Coordination and Design Integrity", align="center"),
                row(
                    [
                        card("tenweb_media_SKBJDDHR9.webp", "Piping", w=31),
                        card("tenweb_media_suviwwpz0.webp", "Detailed Fabrication Drawings", w=31),
                        card("tenweb_media_sb2ktkzf0.webp", "Energy-Efficient Design Support", w=31),
                    ]
                ),
                image(IMG + "tenweb_media_sixh7yo9n.webp", "Integrated MEP BIM coordination model", radius_px=14),
            ]
        ),
        section(
            [
                heading("Manpower Consultancy"),
                text(
                    "<p>We specialize in providing skilled manpower consultancy services for BIM Modellers, CAD Draughtsmen, and Design professionals. Our expertise covers recruitment, selection, and deputation for both local and international projects.</p>"
                ),
                row(
                    [
                        inner(
                            [
                                heading("Key services include:", "h6", font_size=20),
                                icon_list(
                                    [
                                        "Talent pipelining of qualified BIM Modellers with expertise in Revit, Navisworks, and other BIM software.",
                                        "Providing experienced CAD Draughtsmen skilled in detailed drawings, AutoCAD, and related drafting software.",
                                        "Deploying proficient Designers adept in architectural, structural, and MEP design.",
                                    ]
                                ),
                            ],
                            w=48,
                        ),
                        inner(
                            [
                                text(
                                    "<p>We facilitate deputations locally within India as well as abroad, ensuring that our clients receive competent and reliable manpower to meet their project demands. Our comprehensive screening and assessment process guarantees that candidates match your technical and professional requirements. Partner with us to streamline your workforce outsourcing for BIM and CAD projects and gain access to top talent for temporary or long-term deputations.</p>"
                                    "<p>Arighni E-World — At Emrose E-World, we leverage Arighni E-World&rsquo;s advanced BIM engineering to provide reliable solutions.</p>"
                                    "<p>Our services ensure projects are completed efficiently, within budget, and to the highest standards. Partner with us to experience the future.</p>"
                                )
                            ],
                            w=48,
                        ),
                    ]
                ),
            ]
        ),
        section(
            [
                heading("Comprehensive Accounting and Taxation Services for Your Engineering Needs"),
                icon_list(
                    [
                        "Emrose E-World provides end-to-end bookkeeping and accounting solutions tailored for individuals, startups, and established engineering businesses.",
                        "Our services include general ledger management, reconciliation, and financial statement preparation, ensuring every record aligns with statutory requirements and audit standards.",
                        "With timely reporting, you’ll always have a clear view of your financial health and compliance.",
                    ]
                ),
                row(
                    [
                        card("tenweb_media_syqsrazs4.webp", "Bookkeeping &amp; Accounting Services", w=23),
                        card("tenweb_media_suymzd6mm.webp", "Financial Reporting", w=23),
                        card("image_1.webp", "Tax Planning &amp; Returns", w=23),
                        card("image_3.webp", "Financial Accounting for Loan Processing", w=23),
                    ]
                ),
            ]
        ),
        section(
            [
                heading("Other Registrations &amp; Services", align="center"),
                icon_list(
                    [
                        "<strong>Company Incorporations:</strong> Fast-track business setup processes.",
                        "<strong>MSME Registration:</strong> For micro, small, and medium enterprises.",
                        "<strong>GST &amp; TAN Registration:</strong> Seamless, guided process.",
                        "<strong>PAN Card Assistance:</strong> End-to-end application support.",
                        "<strong>Tax Issue Support:</strong> Expert representation and dispute support.",
                    ]
                ),
            ]
        ),
        section(
            [
                row(
                    [
                        inner(
                            [
                                heading("Your Success, Our Priority"),
                                text("<p>Tell us about the discipline, scope and programme of your project. Our drafting and accounting teams will come back to you with a practical plan and a clear price.</p>"),
                                icon_list(
                                    [
                                        "No. 12, Surapet Main Road, Vinayagapuram, Chennai – 600099",
                                        "7010001861 / 9710539409",
                                        "gmroseeworld@gmail.com · arighnieworld@gmail.com",
                                    ],
                                    "fas fa-circle",
                                ),
                            ],
                            w=48,
                        ),
                        inner([html_widget(form_html)], w=48),
                    ]
                )
            ]
        ),
    ]


def gallery_row(items, w=23):
    return row(
        [
            inner(
                [
                    image(IMG + src, cap or alt, radius_px=4),
                    *([text(f"<p>{cap}</p>", color=MUTED, size=14, line=20, align="center")] if cap else []),
                ],
                w=w,
            )
            for src, alt, cap in items
        ],
        gap_n=16,
    )


def page_projects():
    sulur_a = [
        ("Picture4.jpg", "Fire fighting and fire production systems", "Fire fighting and fire production systems"),
        ("Picture5.jpg", "Fire fighting and fire production systems", "Fire fighting and fire production systems"),
        ("Picture3.jpg", "Fire main pipeline from pump room to factory above ground level", "Fire main pipeline from pump room to factory above ground level"),
        ("Picture2.jpg", "Fire main pipeline from pump room to factory under ground level", "Fire main pipeline from pump room to factory under ground level"),
    ]
    sulur_b = [
        ("Picture7-1.jpg", "Fire fighting sprinkler pipelines", "Fire fighting Sprinker Pipelines"),
        ("Picture6-1.jpg", "Fire fighting sprinkler pipelines", "Fire fighting Sprinker Pipelines"),
        ("Picture1-1.jpg", "Fire main pipeline", "Fire Main Pipeline"),
    ]
    mumbai = [
        (f"Picture{n}.jpg", "Pump room project, Mumbai", "")
        for n in (11, 10, 18, 12, 14, 9, 13, 17, 15, 16, 8, 19)
    ]
    return [
        section(
            [
                heading("OUR PROJECT PORTFOLIO", "h1", font_size=48),
                text("<p><strong>SULURPET</strong></p>"),
                gallery_row(sulur_a, w=23),
                gallery_row([(src, alt, cap) for src, alt, cap in sulur_b], w=31),
            ]
        ),
        section(
            [
                heading("MUMBAI"),
                text("<p><strong>Pump Room Project</strong></p>"),
                gallery_row(mumbai, w=23),
            ],
            bg="rgba(128, 122, 122, 0.125)",
        ),
        section(
            [
                heading("MYLAPORE"),
                gallery_row(
                    [
                        ("Picture22.jpg", "Mylapore project drawing", ""),
                        ("Picture21.jpg", "Mylapore project drawing", ""),
                    ],
                    w=48,
                ),
            ]
        ),
        section(
            [
                heading("T NAGAR"),
                row(
                    [
                        inner(
                            [
                                heading("2D &amp; 3D Achitecture &amp; MEP - Eagle View", "h3", font_size=28),
                                image(IMG + "Picture23-1.jpg", "2D and 3D architecture and MEP eagle view"),
                            ],
                            w=48,
                        ),
                        inner(
                            [
                                heading("2D &amp; 3D Achitecture &amp; MEP - Front View", "h3", font_size=28),
                                image(IMG + "Picture25.jpg", "2D and 3D architecture and MEP front view"),
                            ],
                            w=48,
                        ),
                    ]
                ),
            ],
            bg="rgba(128, 122, 122, 0.125)",
        ),
        section(
            [
                heading("FINALIZED TECHNICAL MEP DRAWINGS &amp; RENDERED MODEL VIEWS", align="center"),
                row(
                    [
                        inner([image(IMG + src, alt)], w=23)
                        for src, alt in [
                            ("Picture26-1.png", "Finalized technical MEP drawing"),
                            ("Picture27.png", "Rendered model view"),
                            ("Picture28.png", "Finalized technical MEP drawing"),
                            ("Picture29.png", "Rendered model view"),
                        ]
                    ]
                ),
            ]
        ),
    ]


PRODUCTS = [
    {
        "slug": "north-facing-residential-plan",
        "title": "North Facing Residential Plan",
        "img": "North-Facing.png",
        "thumb": "North-Facing-300x300.png",
        "old": "₹450.00",
        "price": "₹400.00",
        "save": "Save 11%",
        "short": [
            ("Plot size", "26’-11” x 40’-6”"),
            ("Ground Floor", "1 Bed Room, 1 Living Room, 1 Kitchen, 2 Rest Rooms, 2 Car Parking"),
            ("First Floor", "2 Bed Rooms (1 with Balcony), 1 Living Room, 1 Kitchen, 2 Rest Rooms"),
        ],
    },
    {
        "slug": "south-facing-residential-plan",
        "title": "South Facing Residential Plan",
        "img": "South-Facing.png",
        "thumb": "South-Facing-300x300.png",
        "old": "₹350.00",
        "price": "₹300.00",
        "save": "Save 14%",
        "short": [
            ("Plot size", "30’-0” x 40’-0”"),
            ("Ground Floor", "2 Bed Room, 1 Living Room, 1 Kitchen, 1 Pooja Room, 2 Rest Rooms, 1 Car Parking"),
        ],
    },
    {
        "slug": "west-facing-residential-plan",
        "title": "West Facing Residential Plan",
        "img": "West-Facing.png",
        "thumb": "West-Facing-300x300.png",
        "old": "₹350.00",
        "price": "₹300.00",
        "save": "Save 14%",
        "short": [
            ("Plot size", "30’-0” x 40’-0”"),
            ("Ground Floor", "2 Bed Room, 1 Living Room, 1 Kitchen, 1 Pooja Room, 2 Rest Rooms, 1 Car Parking"),
        ],
    },
    {
        "slug": "east-facing-residential-plan",
        "title": "East Facing Residential Plan",
        "img": "East-Facing.png",
        "thumb": "East-Facing-300x300.png",
        "old": "₹350.00",
        "price": "₹300.00",
        "save": "Save 14%",
        "short": [
            ("Plot size", "30’-0” x 41’-0”"),
            ("Ground Floor", "1 Master Bed Room, 1 Kids Bed Room, 1 Living Room, 1 Kitchen, 1 Pooja Room, 1 Rest Room, 1 Car Parking"),
        ],
    },
    {
        "slug": "first-floor-residential-plan",
        "title": "First Floor Residential Plan",
        "img": "First-Floor.png",
        "thumb": "First-Floor-300x300.png",
        "old": "₹250.00",
        "price": "₹200.00",
        "save": "Save 20%",
        "short": [
            ("Plot size", "32’-0” x 36’-10”"),
            ("Layout", "1 Bed Room, 1 Hall, 1 Kitchen, 1 Dining Room with service area, 2 Rest Rooms"),
        ],
    },
]


def product_card(p, w=18):
    return inner(
        [
            text("<p style=\"background:#3A5BCC;color:#fff;display:inline-block;padding:4px 10px;border-radius:4px;font-size:12px\">Sale</p>", color=WHITE, size=12, line=16),
            image(IMG + p["thumb"], p["title"]),
            heading(p["title"], "h5", font_size=16),
            text(f"<p><del>{p['old']}</del> <strong>{p['price']}</strong></p>", color=ACCENT, size=16, line=24),
            button("View details", f"/product/{p['slug']}/", variant="ghost"),
        ],
        w=w,
        settings={
            "background_background": "classic",
            "background_color": WHITE,
            "padding": pad(12, 12, 20, 12),
            "border_border": "solid",
            "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
            "border_color": "#e8edf5",
            "border_radius": radius(4),
        },
    )


def page_shop():
    return [
        hero_section(
            "Innovative BIM &amp; Engineering Solutions",
            "Emrose E-World delivers precision-driven BIM engineering and reliable accounting solutions for modern businesses.",
            image_file="Data-Centre-Plant_1200px-3d60931e.jpeg",
            cta=("Shop Now", "#products"),
            min_vh=55,
            overlay=0.5,
            h1_size=48,
        ),
        section(
            [
                heading("Residential Plan Drawings"),
                row([product_card(p, w=18) for p in PRODUCTS], gap_n=16),
            ]
        ),
    ]


def page_cart():
    return [
        section(
            [
                heading("Cart", "h1", font_size=48),
                text("<p>Your cart is currently empty.</p>", color=MUTED),
                button("Return to shop", "/shop/"),
            ],
            padding=(80, 22, 40, 22),
        ),
        section(
            [
                heading("New in store"),
                row([product_card(p, w=23) for p in PRODUCTS[:4]], gap_n=16),
            ]
        ),
    ]


def page_product(p):
    related = [x for x in PRODUCTS if x["slug"] != p["slug"]][:4]
    details = "".join(f"<p><strong>{k}</strong> {v}</p>" for k, v in p["short"])
    return [
        section(
            [
                text(
                    f'<p><a href="/">Home</a> / <a href="/shop/">Shop</a> / {p["title"]}</p>',
                    color=MUTED,
                    size=14,
                    line=20,
                ),
                row(
                    [
                        inner([image(IMG + p["img"], p["title"])], w=48),
                        inner(
                            [
                                heading(p["title"], "h1", font_size=40),
                                text(f"<p><del>{p['old']}</del> <strong>{p['price']}</strong></p>", color=ACCENT, size=22, line=30),
                                text(f"<p>{p['save']}</p>", color="#0a7a3e", size=14, line=20),
                                text(details),
                                button("Add to cart", "/cart/"),
                                text("<p><strong>Category:</strong> Uncategorized</p>", color=MUTED, size=14, line=20),
                            ],
                            w=48,
                        ),
                    ]
                ),
                heading("Description"),
                text(details),
            ]
        ),
        section(
            [
                heading("Related products", align="center"),
                row([product_card(x, w=23) for x in related], gap_n=16),
            ],
            bg="#f3f4f6",
        ),
    ]


def page_legal(title, filename):
    return [
        section(
            [heading(title, "h1", font_size=48)],
            bg="#f3f4f6",
            padding=(64, 22, 64, 22),
        ),
        section([text(extract_legal(filename), size=16, line=28)]),
    ]


def page_header():
    links = [
        ("About Us", "/about-us/"),
        ("Careers", "/career-corner/"),
        ("Projects", "/projects/"),
        ("Services", "/services/"),
        ("Shop", "/shop/"),
    ]
    nav = [
        inner([image(IMG + "Emrose-E-World-Logo-Final-scaled-e1772373098355.png", "Emrose E-World Logo")], w=18),
        inner(
            [
                row(
                    [inner([button(label, url, variant="ghost")], w=18) for label, url in links],
                    gap_n=8,
                )
            ],
            w=62,
        ),
        inner([button("Contact Us", "/contact/")], w=18),
    ]
    return [
        container(
            [row(nav, gap_n=12)],
            settings={
                "content_width": "full",
                "background_background": "classic",
                "background_color": "rgba(255,255,255,0.96)",
                "padding": pad(12, 22, 12, 22),
                "flex_align_items": "center",
            },
        )
    ]


def page_footer():
    col = lambda title, items: inner(
        [heading(title, "h4", color=WHITE, font_size=18)]
        + [text(f'<p><a style="color:#d7deea" href="{url}">{label}</a></p>', color="#d7deea", size=15, line=24) for label, url in items],
        w=18,
    )
    return [
        container(
            [
                row(
                    [
                        inner(
                            [
                                text("<p>Professional Support Services</p>", color=ACCENT, size=13, line=18),
                                heading("Emrose E-World", "h3", color=WHITE, font_size=28),
                                text(
                                    "<p>Delivering dependable drafting, accounting, and business support solutions with a focus on precision, professionalism, and long-term client value.</p>",
                                    color="#d7deea",
                                    size=15,
                                    line=24,
                                ),
                                button("Contact Us", "/contact/"),
                            ],
                            w=40,
                        ),
                        col("Design &amp; Drafting", [("AutoCAD", "/services/#cad-drafting"), ("BIM", "/services/#bim-consulting"), ("Deputation", "/services/#deputation-services")]),
                        col("Accounting", [("Maintaining Accounts", "/services/#accounting"), ("Direct & Indirect Taxes", "/services/#accounting"), ("Registration Services", "/services/#registrations")]),
                        col("Company", [("About Us", "/about-us/"), ("Projects", "/projects/"), ("Contact", "/contact/")]),
                    ]
                ),
                text(
                    '<p>© 2026 Emrose E-World. All rights reserved. &nbsp; <a style="color:#d7deea" href="/terms-and-conditions/">Terms &amp; Conditions</a> &nbsp; <a style="color:#d7deea" href="/privacy-policy/">Privacy Policy</a></p>',
                    color="#d7deea",
                    size=13,
                    line=20,
                ),
            ],
            settings={
                "content_width": "boxed",
                "boxed_width": dim(BOX),
                "background_background": "classic",
                "background_color": "#343a40",
                "padding": pad(64, 22, 40, 22),
            },
        )
    ]


def main():
    # Header Emrose is generated by scripts/build_header_emrose.py
    # (self-contained with mega menu, sticky, responsive CSS+JS)
    import subprocess, sys
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_header_emrose.py")], check=True)

    files = [
        save("Home", page_home()),
        save("About Us", page_about()),
        save("Career Corner", page_careers()),
        save("Contact", page_contact()),
        save("Services", page_services()),
        save("Projects", page_projects()),
        save("Shop", page_shop()),
        save("Cart", page_cart()),
        save("Privacy Policy", page_legal("Privacy Policy", "privacy-policy.html")),
        save("Terms and Conditions", page_legal("Terms and Conditions", "terms-and-conditions.html")),
        save("Header", page_header(), "section"),
        save("Footer", page_footer(), "section"),
    ]
    for p in PRODUCTS:
        files.append(save(p["title"], page_product(p)))
    print(f"Wrote {len(files)} templates to {OUT}")
    for f in files:
        print(f" - {f.name} ({f.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
