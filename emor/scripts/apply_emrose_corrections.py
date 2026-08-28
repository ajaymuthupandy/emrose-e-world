"""Build corrected Elementor JSON from the Emrose Final Correction PDF."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

OUT = Path(r"C:\Users\anura\Local Sites\demo-site\app\public\wp-content\uploads\emrose-ref\native-corrections")
IMG = "http://demo-site.local/wp-content/uploads/emrose-ref/assets/img/"
LOGO = IMG + "Emrose-E-World-Logo-Final-scaled-e1772373098355.png"
ARIGHNI = IMG + "Arighni-Logo-Final-600x450.png"
SITE_FONT = "Zilla Slab"
ABOUT_FONT = "Courgette"
INK = "#20293a"
MUTED = "#475467"
ACCENT = "#3A5BCC"
DARK_BLUE = "#1e3a8a"


def uid(*parts: str) -> str:
    return hashlib.md5("|".join(parts).encode()).hexdigest()[:7]


def box(size=1280):
    return {"unit": "px", "size": size, "sizes": []}


def gap(n):
    return {"column": str(n), "row": str(n), "unit": "px", "isLinked": True, "size": n}


def pad(t, r, b, l):
    return {"unit": "px", "top": str(t), "right": str(r), "bottom": str(b), "left": str(l), "isLinked": False}


def pad0():
    return {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}


def con(cid, settings, elements, inner=True):
    return {"id": cid, "elType": "container", "isInner": inner, "settings": settings, "elements": elements}


def widget(wid, wtype, settings):
    return {"id": wid, "elType": "widget", "widgetType": wtype, "isInner": False, "elements": [], "settings": settings}


def typo(family, size, lh, weight="500", italic=True, spacing=None):
    s = {
        "typography_typography": "custom",
        "typography_font_family": family,
        "typography_font_size": {"unit": "px", "size": size, "sizes": []},
        "typography_font_weight": weight,
        "typography_line_height": {"unit": "px", "size": lh, "sizes": []},
        "typography_font_style": "italic" if italic else "normal",
    }
    if spacing is not None:
        s["typography_letter_spacing"] = {"unit": "px", "size": spacing, "sizes": []}
    return s


def heading(hid, title, tag="h2", color=INK, size=32, lh=40, weight="700", link="", family=SITE_FONT, italic=True, align="left"):
    s = {
        "title": title,
        "header_size": tag,
        "align": align,
        "title_color": color,
        "title_hover_color": DARK_BLUE,
        **typo(family, size, lh, weight, italic, 0.4),
        "custom_css": (
            "selector .elementor-heading-title { margin: 0; letter-spacing: 0.4px; }\n"
            "selector .elementor-heading-title:hover, selector .elementor-heading-title a:hover { color: #1e3a8a !important; }"
        ),
    }
    if link:
        s["link"] = {"url": link, "is_external": "", "nofollow": ""}
    return widget(hid, "heading", s)


def text_editor(tid, html, color=MUTED, size=21, lh=32, family=SITE_FONT, italic=True, align="left"):
    return widget(tid, "text-editor", {
        "editor": html,
        "align": align,
        "text_color": color,
        **typo(family, size, lh, "500", italic),
        "custom_css": "selector p { margin: 0 0 12px; } selector p:last-child { margin-bottom: 0; }",
    })


def icon_list(lid, items, color=MUTED, size=21, family=SITE_FONT):
    rows = []
    for i, item in enumerate(items):
        if isinstance(item, (list, tuple)):
            text, url = item[0], item[1]
        else:
            text, url = item, ""
        row = {"text": text, "_id": uid(lid, str(i)), "selected_icon": {"value": "", "library": ""}}
        if url:
            row["link"] = {"url": url, "is_external": "", "nofollow": ""}
        rows.append(row)
    return widget(lid, "icon-list", {
        "icon_list": rows,
        "text_color": color,
        "icon_typography_typography": "custom",
        "icon_typography_font_family": family,
        "icon_typography_font_size": {"unit": "px", "size": size, "sizes": []},
        "icon_typography_font_weight": "500",
        "icon_typography_font_style": "italic",
        "icon_typography_line_height": {"unit": "px", "size": size + 10, "sizes": []},
        "space_between": {"unit": "px", "size": 6, "sizes": []},
        "custom_css": (
            "selector .elementor-icon-list-icon { display: none; }\n"
            "selector .elementor-icon-list-text { letter-spacing: 0.3px; }\n"
            "selector a .elementor-icon-list-text:hover { color: #1e3a8a !important; }"
        ),
    })


def btn(bid, label, url, outline=False):
    s = {
        "text": label,
        "link": {"url": url, "is_external": "", "nofollow": ""},
        "button_text_color": ACCENT if outline else "#FFFFFF",
        "background_color": "#FFFFFF" if outline else ACCENT,
        "hover_color": "#FFFFFF",
        "button_background_hover_color": DARK_BLUE,
        "border_radius": {"unit": "px", "top": "4", "right": "4", "bottom": "4", "left": "4", "isLinked": True},
        "button_padding": {"unit": "px", "top": "12", "right": "22", "bottom": "12", "left": "22", "isLinked": False},
        **typo(SITE_FONT, 16, 20, "700", True),
    }
    if outline:
        s["border_border"] = "solid"
        s["border_width"] = {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True}
        s["border_color"] = ACCENT
    return widget(bid, "button", s)


def image_widget(iid, src, alt="", contain=True):
    css = (
        "selector img { width: 100% !important; height: auto !important; max-height: none !important; "
        "object-fit: contain !important; display: block; }"
        if contain else
        "selector img { width: 100% !important; height: auto !important; object-fit: cover; display: block; }"
    )
    return widget(iid, "image", {
        "image": {"url": src, "id": "", "alt": alt, "source": "url", "size": ""},
        "image_size": "full",
        "align": "center",
        "image_object_fit": "contain" if contain else "cover",
        "custom_css": css,
    })


def section(cid, elements, top=40, bottom=40, css_id="", bg="", extra=None):
    settings = {
        "content_width": "boxed",
        "boxed_width": box(1280),
        "flex_direction": "column",
        "flex_gap": gap(16),
        "padding": pad(top, 22, bottom, 22),
    }
    if css_id:
        settings["_css_id"] = css_id
        settings["custom_css"] = "selector { scroll-margin-top: 110px; }"
    if bg:
        settings["background_background"] = "classic"
        settings["background_color"] = bg
    if extra:
        settings.update(extra)
    return con(cid, settings, elements, inner=False)


def page_doc(title, content, extra_css=""):
    settings = {"hide_title": "yes", "background_background": "classic", "background_color": "#FFFFFF"}
    if extra_css:
        settings["custom_css"] = extra_css
    return {"title": title, "type": "page", "version": "0.4", "page_settings": settings, "content": content}


def form_widget(kind: str):
    if kind == "career":
        fields = [
            {"custom_id": "name", "field_type": "text", "field_label": "Name", "required": "true", "width": "100", "_id": uid("cf", "name")},
            {"custom_id": "email", "field_type": "email", "field_label": "Email", "required": "true", "width": "50", "_id": uid("cf", "email")},
            {"custom_id": "phone", "field_type": "tel", "field_label": "Phone", "required": "true", "width": "50", "_id": uid("cf", "phone")},
            {"custom_id": "discipline", "field_type": "select", "field_label": "Discipline", "required": "true",
             "field_options": "Piping\nHVAC\nFire\nPHE\nElectrical/ELV\nArchitectural/Structural", "width": "50", "_id": uid("cf", "disc")},
            {"custom_id": "software_known", "field_type": "select", "field_label": "Software Known", "required": "true",
             "field_options": "Revit\nAutoCAD\nSP3D\nAutoplant 3D\nED3D", "width": "50", "_id": uid("cf", "soft")},
            {"custom_id": "role", "field_type": "text", "field_label": "Role applying for", "width": "100", "_id": uid("cf", "role")},
            {"custom_id": "message", "field_type": "textarea", "field_label": "Message", "width": "100", "_id": uid("cf", "msg")},
            {"custom_id": "resume", "field_type": "upload", "field_label": "Resume / CV", "width": "100", "_id": uid("cf", "file")},
        ]
        name, subject, submit = "Career Application", "Career application from Emrose E-World", "Submit Application"
    elif kind == "mep":
        fields = [
            {"custom_id": "name", "field_type": "text", "field_label": "Name", "required": "true", "width": "50", "_id": uid("mf", "name")},
            {"custom_id": "email", "field_type": "email", "field_label": "Email", "required": "true", "width": "50", "_id": uid("mf", "email")},
            {"custom_id": "phone", "field_type": "tel", "field_label": "Phone", "required": "true", "width": "50", "_id": uid("mf", "phone")},
            {"custom_id": "company", "field_type": "text", "field_label": "Company", "width": "50", "_id": uid("mf", "co")},
            {"custom_id": "discipline", "field_type": "select", "field_label": "Discipline", "required": "true",
             "field_options": "Piping\nHVAC\nFire\nPHE\nElectrical/ELV\nArchitectural/Structural", "width": "50", "_id": uid("mf", "disc")},
            {"custom_id": "drawing_requirement", "field_type": "text", "field_label": "Drawing Requirement", "required": "true", "width": "50", "_id": uid("mf", "draw")},
            {"custom_id": "message", "field_type": "textarea", "field_label": "Message", "required": "true", "width": "100", "_id": uid("mf", "msg")},
            {"custom_id": "files", "field_type": "upload", "field_label": "File Upload", "width": "100", "_id": uid("mf", "file")},
        ]
        name, subject, submit = "MEP Drawing Enquiry", "MEP Drawing Requirement enquiry", "Send Enquiry"
    else:
        fields = [
            {"custom_id": "name", "field_type": "text", "field_label": "Name", "required": "true", "width": "50", "_id": uid("ct", "name")},
            {"custom_id": "email", "field_type": "email", "field_label": "Email", "required": "true", "width": "50", "_id": uid("ct", "email")},
            {"custom_id": "phone", "field_type": "tel", "field_label": "Phone", "width": "100", "_id": uid("ct", "phone")},
            {"custom_id": "subject", "field_type": "text", "field_label": "Subject", "width": "100", "_id": uid("ct", "subject")},
            {"custom_id": "message", "field_type": "textarea", "field_label": "Message", "required": "true", "width": "100", "_id": uid("ct", "msg")},
        ]
        name, subject, submit = "Contact Form", "New contact from Emrose E-World website", "Submit"
    return widget(uid("form", kind), "form", {
        "form_name": name,
        "form_fields": fields,
        "submit_button_text": submit,
        "button_text": submit,
        "submit_actions": ["email"],
        "email_to": "gmroseeworld@gmail.com",
        "email_subject": subject,
        "button_background_color": ACCENT,
        "button_text_color": "#FFFFFF",
        "button_background_hover_color": DARK_BLUE,
        "button_border_radius": {"unit": "px", "top": "4", "right": "4", "bottom": "4", "left": "4", "isLinked": True},
        "button_text_padding": {"unit": "px", "top": "12", "right": "24", "bottom": "12", "left": "24", "isLinked": False},
        "field_background_color": "#FFFFFF",
        "field_border_color": "#d5dbe6",
        "field_border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
        "field_border_radius": {"unit": "px", "top": "4", "right": "4", "bottom": "4", "left": "4", "isLinked": True},
        **typo(SITE_FONT, 16, 22, "500", True),
    })


def mega_col(key, title, url, items):
    linked = [(label, url) for label in items]
    return con(uid(key, "col"), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_gap": gap(8),
        "padding": pad0(),
        "width": {"unit": "%", "size": 25, "sizes": []},
    }, [
        heading(uid(key, "h"), title, "h4", "#111827", 16, 22, "700", url),
        icon_list(uid(key, "list"), linked, MUTED, 15),
    ])


HEADER_CSS = """
selector {
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-bottom: 1px solid rgba(20,28,45,0.08);
  box-shadow: 0 8px 28px rgba(16,24,40,0.06);
  overflow: visible;
}
selector > .e-con-inner {
  min-height: 96px;
  max-width: 1280px;
  width: 100%;
  margin-inline: auto;
  padding: 0 22px !important;
  box-sizing: border-box;
  display: flex;
  flex-direction: row;
  align-items: center !important;
  justify-content: space-between;
  gap: 16px;
}
selector > .e-con-inner > .e-con:nth-child(1),
selector > .e-con-inner > .e-con:nth-child(3) {
  flex: 0 0 auto !important;
  width: auto !important;
  max-width: none !important;
}
selector > .e-con-inner > .e-con:nth-child(2) {
  flex: 1 1 auto !important;
  min-width: 0;
  align-items: center;
  justify-content: center;
}
selector .elementor-widget-image img {
  display: block;
  height: 72px !important;
  width: auto !important;
  max-width: 220px !important;
  object-fit: contain !important;
}
selector .e-n-menu-title-text {
  font-family: "Zilla Slab", serif !important;
  font-size: 17px !important;
  font-weight: 600 !important;
  font-style: italic !important;
  letter-spacing: 0.4px !important;
  color: #20293a !important;
}
selector .e-n-menu-item:hover .e-n-menu-title-text,
selector .e-n-menu-item[aria-current="page"] .e-n-menu-title-text,
selector .e-n-menu-item[aria-expanded="true"] .e-n-menu-title-text {
  color: #1e3a8a !important;
}
selector .elementor-heading-title:hover,
selector .elementor-heading-title a:hover,
selector a .elementor-icon-list-text:hover {
  color: #1e3a8a !important;
}
selector .e-n-menu-content {
  left: 50% !important;
  width: min(980px, calc(100vw - 70px)) !important;
  transform: translateX(-50%) !important;
}
@media (max-width: 1024px) {
  selector .elementor-widget-image img { height: 56px !important; }
}
""".strip()


def build_header():
    items_meta = [
        {"title": "About Us", "url": "/about-us/", "drop": False},
        {"title": "Careers", "url": "/career-corner/", "drop": False},
        {"title": "Projects", "url": "/projects/", "drop": False},
        {"title": "Services", "url": "/services/", "drop": True},
        {"title": "Shop", "url": "/shop/", "drop": False},
    ]
    menu_items, children = [], []
    for item in items_meta:
        iid = uid("mi", item["title"])
        menu_items.append({
            "_id": iid,
            "item_title": item["title"],
            "item_link": {"url": item["url"], "is_external": "", "nofollow": ""},
            "item_dropdown_content": "yes" if item["drop"] else "no",
        })
        if item["drop"]:
            children.append(con(uid("svc-drop"), {
                "content_width": "full",
                "_title": "Services",
                "flex_direction": "row",
                "flex_gap": gap(16),
                "padding": pad(16, 18, 16, 18),
                "background_background": "classic",
                "background_color": "#FFFFFF",
            }, [
                mega_col("bimc", "BIM Consulting Services", "/services/#bim-consulting", [
                    "Implementation & Strategy",
                    "BIM Coordination & Clash Deduction",
                    "3D Modeling and Content Creation",
                    "Others",
                ]),
                mega_col("cad", "CAD Drafting Services", "/services/#cad-drafting", [
                    "Piping", "Fire Fighting & Protection System", "HVAC", "PHE",
                    "Electrical / ELV", "Architectural", "Structural",
                ]),
                mega_col("bimm", "BIM Modeling Services", "/services/#bim-modeling", [
                    "Piping", "Fire Fighting & Protection System", "HVAC", "PHE", "Electrical / ELV",
                ]),
                mega_col("dep", "Deputation Services", "/services/#deputation", [
                    "BIM Modeler", "CAD Draughtsman", "Designer Professional",
                ]),
            ]))
        else:
            children.append(con(uid("empty", item["title"]), {"content_width": "full", "_title": item["title"], "padding": pad0()}, []))

    mega = widget(uid("mega"), "mega-menu", {
        "menu_name": "Primary",
        "menu_items": menu_items,
        "content_width": "fit_to_content",
        "content_horizontal_position": "center",
        "item_layout": "horizontal",
        "open_on": "hover",
        "breakpoint_selector": "tablet",
        "menu_item_title_space_between": {"unit": "px", "size": 8, "sizes": []},
        "menu_item_title_typography_typography": "custom",
        "menu_item_title_typography_font_family": SITE_FONT,
        "menu_item_title_typography_font_size": {"unit": "px", "size": 17, "sizes": []},
        "menu_item_title_typography_font_weight": "600",
        "menu_item_title_typography_font_style": "italic",
        "menu_item_title_typography_letter_spacing": {"unit": "px", "size": 0.4, "sizes": []},
        "menu_item_title_text_color_normal": INK,
        "menu_item_title_text_color_hover": DARK_BLUE,
        "menu_item_title_text_color_active": DARK_BLUE,
        "menu_item_title_padding": {"unit": "px", "top": "12", "right": "16", "bottom": "12", "left": "16", "isLinked": False},
        "item_position_horizontal": "center",
    })
    mega["elements"] = children

    logo = widget(uid("logo"), "image", {
        "image": {"url": LOGO, "id": "", "alt": "Emrose E-World Logo", "source": "url", "size": ""},
        "image_size": "full",
        "align": "left",
        "width": {"unit": "px", "size": 72, "sizes": []},
        "height": {"unit": "px", "size": 72, "sizes": []},
        "image_object_fit": "contain",
        "link_to": "custom",
        "link": {"url": "/", "is_external": "", "nofollow": ""},
    })
    cta = widget(uid("cta"), "button", {
        "text": "Contact Us",
        "link": {"url": "/contact/", "is_external": "", "nofollow": ""},
        "align": "right",
        "background_color": "#3d63ff",
        "background_color_b": "#2343cb",
        "background_background": "gradient",
        "background_gradient_angle": {"unit": "deg", "size": 135, "sizes": []},
        "button_text_color": "#FFFFFF",
        "hover_color": "#FFFFFF",
        "button_background_hover_color": DARK_BLUE,
        "border_radius": {"unit": "px", "top": "14", "right": "14", "bottom": "14", "left": "14", "isLinked": True},
        "button_padding": {"unit": "px", "top": "14", "right": "22", "bottom": "14", "left": "22", "isLinked": False},
        **typo(SITE_FONT, 15, 18, "700", True),
    })
    bar = con(uid("hdr-bar"), {
        "content_width": "boxed",
        "boxed_width": box(1280),
        "flex_direction": "row",
        "flex_align_items": "center",
        "flex_justify_content": "space-between",
        "min_height": {"unit": "px", "size": 96, "sizes": []},
        "padding": pad0(),
        "background_background": "classic",
        "background_color": "rgba(255,255,255,0.96)",
        "sticky": "top",
        "sticky_offset": 0,
        "custom_css": HEADER_CSS,
    }, [
        con(uid("logo-wrap"), {"content_width": "full", "flex_grow": 0, "padding": pad0()}, [logo]),
        con(uid("nav-wrap"), {"content_width": "full", "flex_grow": 1, "flex_justify_content": "center", "padding": pad0()}, [mega]),
        con(uid("cta-wrap"), {"content_width": "full", "flex_grow": 0, "flex_justify_content": "flex-end", "padding": pad0()}, [cta]),
    ], inner=False)
    return {"title": "EMROSE — Header", "type": "header", "page_settings": {"hide_title": "yes"}, "content": [bar]}


def footer_col(key, title, items):
    return con(uid("ft", key), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_gap": gap(8),
        "padding": pad0(),
        "width": {"unit": "%", "size": 25, "sizes": []},
        "width_tablet": {"unit": "%", "size": 50, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
    }, [
        heading(uid("ft", key, "h"), title, "h4", "#FFFFFF", 20, 26, "700"),
        icon_list(uid("ft", key, "l"), items, "#c9d6e6", 16),
    ])


def build_footer():
    brand = con(uid("ft", "brand"), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_gap": gap(10),
        "padding": pad0(),
        "width": {"unit": "%", "size": 25, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
    }, [
        text_editor(uid("ft", "kicker"), "<p>Professional Support Services</p>", "#c9d6e6", 14, 20),
        heading(uid("ft", "name"), "Emrose E-World", "h3", "#FFFFFF", 24, 30, "700"),
        text_editor(uid("ft", "blurb"), "<p>Delivering dependable drafting, accounting, and business support solutions with a focus on precision, professionalism, and long-term client value.</p>", "#c9d6e6", 16, 24),
        btn(uid("ft", "cta"), "Contact Us", "/contact/"),
    ])
    row = con(uid("ft", "row"), {
        "content_width": "boxed",
        "boxed_width": box(1280),
        "flex_direction": "row",
        "flex_wrap": "wrap",
        "flex_gap": gap(24),
        "padding": pad(40, 22, 24, 22),
    }, [
        brand,
        footer_col("model", "Modeling & Draughting", [
            ("AutoCAD", "/services/#cad-drafting"),
            ("BIM", "/services/#bim-modeling"),
            ("Autoplant 3D", "/services/#cad-drafting"),
            ("SP3D/ED3D", "/services/#cad-drafting"),
        ]),
        footer_col("acc", "Accounting", [
            ("Maintaining Accounts", "/services/#accounting"),
            ("Direct & Indirect Taxes", "/services/#accounting"),
            ("Registration Services", "/services/#accounting"),
        ]),
        footer_col("co", "Company", [
            ("About Us", "/about-us/"),
            ("Projects", "/projects/"),
            ("Contact", "/contact/"),
        ]),
    ], inner=False)
    legal = con(uid("ft", "legal"), {
        "content_width": "boxed",
        "boxed_width": box(1280),
        "flex_direction": "row",
        "flex_align_items": "center",
        "flex_justify_content": "space-between",
        "flex_wrap": "wrap",
        "padding": pad(12, 22, 16, 22),
        "border_border": "solid",
        "border_width": {"unit": "px", "top": "1", "right": "0", "bottom": "0", "left": "0", "isLinked": False},
        "border_color": "rgba(255,255,255,0.12)",
    }, [
        text_editor(uid("ft", "copy"), "<p>© 2026 Emrose E-World. All rights reserved. &nbsp; <a href=\"/terms-and-conditions/\">Terms &amp; Conditions</a> &nbsp; <a href=\"/privacy-policy/\">Privacy Policy</a></p>", "#c9d6e6", 14, 20),
        widget(uid("ft", "soc"), "social-icons", {
            "social_icon_list": [
                {"social_icon": {"value": "fab fa-facebook-f", "library": "fa-brands"}, "link": {"url": "#", "is_external": "", "nofollow": ""}, "_id": uid("fb")},
                {"social_icon": {"value": "fab fa-linkedin-in", "library": "fa-brands"}, "link": {"url": "#", "is_external": "", "nofollow": ""}, "_id": uid("in")},
                {"social_icon": {"value": "fab fa-x-twitter", "library": "fa-brands"}, "link": {"url": "#", "is_external": "", "nofollow": ""}, "_id": uid("x")},
            ],
            "shape": "circle",
            "align": "right",
            "icon_color": "custom",
            "icon_primary_color": "rgba(255,255,255,0.12)",
            "icon_secondary_color": "#d7deea",
        }),
    ], inner=False)
    wrap = con(uid("ft", "wrap"), {
        "content_width": "full",
        "flex_direction": "column",
        "padding": pad0(),
        "background_background": "classic",
        "background_color": "#081224",
        "custom_css": "selector { background: linear-gradient(180deg,#081224 0%,#0b1730 50%,#0d1b36 100%) !important; }",
    }, [row, legal], inner=False)
    return {"title": "EMROSE — Footer", "type": "footer", "page_settings": {"hide_title": "yes"}, "content": [wrap]}


def build_home():
    hero = con(uid("home", "hero"), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_justify_content": "center",
        "flex_align_items": "flex-start",
        "min_height": {"unit": "vh", "size": 100, "sizes": []},
        "padding": pad(120, 22, 48, 22),
        "background_background": "classic",
        "background_image": {"url": IMG + "Data-Centre-Plant_1200px-3d60931e.jpeg", "id": "", "source": "url", "size": "", "alt": "Data centre MEP plant"},
        "background_position": "center center",
        "background_repeat": "no-repeat",
        "background_size": "contain",
        "background_color": "#e8eef3",
        "background_overlay_background": "classic",
        "background_overlay_color": "rgba(255,255,255,0.18)",
        "custom_css": (
            "selector { min-height: calc(100vh - 96px) !important; background-color: #dfe7ee !important; }\n"
            "selector { background-size: contain !important; background-repeat: no-repeat !important; background-position: center center !important; }\n"
            "selector > .e-con-inner { max-width: 1280px; margin: 0 auto; width: 100%; }"
        ),
    }, [
        con(uid("home", "copy"), {
            "content_width": "boxed",
            "boxed_width": box(720),
            "flex_direction": "column",
            "flex_gap": gap(14),
            "padding": pad(20, 22, 20, 22),
            "background_background": "classic",
            "background_color": "rgba(255,255,255,0.88)",
            "border_radius": {"unit": "px", "top": "8", "right": "8", "bottom": "8", "left": "8", "isLinked": True},
        }, [
            heading(uid("home", "h"), "Welcome to Emrose E-World", "h1", INK, 32, 40, "700"),
            text_editor(uid("home", "p"), "<p>At Emrose E-World, our multidisciplinary team of BIM engineers, CAD experts, and accounting professionals deliver accurate, efficient, and sustainable solutions tailored for modern construction and business needs.</p>", INK, 21, 32),
            con(uid("home", "btns"), {
                "content_width": "full",
                "flex_direction": "row",
                "flex_wrap": "wrap",
                "flex_gap": gap(12),
                "padding": pad0(),
            }, [
                btn(uid("home", "more"), "Learn More", "/about-us/", outline=True),
                btn(uid("home", "enq"), "MEP Drawing Enquiry", "/services/#mep-enquiry"),
            ]),
        ]),
    ], inner=False)
    return page_doc("Home", [hero])


ABOUT_CSS = """
selector, selector .elementor-heading-title, selector .elementor-widget-text-editor, selector .elementor-icon-list-text, selector .elementor-button-text {
  font-family: Courgette, cursive !important;
  font-style: normal !important;
}
selector .elementor-heading-title { letter-spacing: 0.5px; }
"""


def service_card(key, img, alt, title, body, url):
    return con(uid("sc", key), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_gap": gap(10),
        "padding": pad0(),
        "width": {"unit": "%", "size": 25, "sizes": []},
        "width_tablet": {"unit": "%", "size": 50, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
        "background_background": "classic",
        "background_color": "#FFFFFF",
        "border_border": "solid",
        "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
        "border_color": "#e6e9ef",
        "border_radius": {"unit": "px", "top": "8", "right": "8", "bottom": "8", "left": "8", "isLinked": True},
    }, [
        image_widget(uid("sc", key, "img"), img, alt, contain=True),
        con(uid("sc", key, "copy"), {
            "content_width": "full",
            "flex_direction": "column",
            "flex_gap": gap(8),
            "padding": pad(8, 14, 16, 14),
        }, [
            heading(uid("sc", key, "h"), title, "h3", INK, 22, 28, "700", url, ABOUT_FONT, False),
            text_editor(uid("sc", key, "p"), f"<p>{body}</p>", MUTED, 18, 26, ABOUT_FONT, False),
        ]),
    ])


def build_about():
    f, it = ABOUT_FONT, False
    who = section("about-who", [
        heading("who-h", "Who we are", "h2", INK, 32, 40, "700", "", f, it),
        heading("who-em", "Emrose E-World", "h3", INK, 24, 32, "700", "", f, it),
        text_editor("who-em-p", "<p>Emrose E-World is a professional MEP drafting service provider specializing in precise mechanical, electrical and plumbing CAD drawings. We deliver accurate, code-compliant designs that streamline construction projects across residential, commercial, and industrial sectors. Our experienced team uses the latest tools like AutoCAD MEP and Revit MEP to provide detailed Fire, HVAC, Electrical and PHE layouts, ensuring cost-effective, error-free and timely project delivery. We collaborate closely with architects, structural and consultants to meet specific client needs with seamless BIM integration. Start your project with us for reliable, efficient and customized MEP drafting solutions that enhance project quality and reduce costs.</p>", MUTED, 21, 32, f, it),
        heading("who-ar", "Arighni E-World", "h3", INK, 24, 32, "700", "", f, it),
        text_editor("who-ar-p", "<p>Arighni E-World is a specialized accounting and taxation concern empowering startups and MSMEs with tailored financial solutions for growth and compliance. We provide essential services like bookkeeping, GST filings, income tax returns and tax optimization, using tech-driven tools to simplify operations and reduce costs for small businesses. Get in touch with Arighni E-World for affordable, expert support that helps startups and MSMEs navigate regulations and scale efficiently</p>", MUTED, 21, 32, f, it),
    ], 48, 32)
    cards = section("about-cards", [
        con("about-card-row", {
            "content_width": "full",
            "flex_direction": "row",
            "flex_wrap": "wrap",
            "flex_gap": gap(16),
            "padding": pad0(),
        }, [
            service_card("bimcad", IMG + "Screenshot-2026-03-24-184218.png", "BIM and CAD drafting schematic", "BIM & CAD Drafting Excellence", "Precise mechanical, electrical and plumbing drawings produced to code and ready for construction.", "/services/#cad-drafting"),
            service_card("coord", IMG + "Screenshot-2026-03-24-184322.png", "BIM coordination workstation", "MEP BIM Coordination Solutions", "Clash detection and multi-discipline coordination that resolves conflicts before they reach site.", "/services/#bim-consulting"),
            service_card("dep", IMG + "tenweb_media_shqegtl7n.webp", "Deputation Services", "Deputation Services", "Screened BIM Modellers, CAD Draughtsmen and Designers deputed locally in India and abroad.", "/services/#deputation"),
            service_card("acc", IMG + "Upload-1.jpg", "Accounting and Taxation", "Accounting & Taxation Services", "End-to-end bookkeeping, GST and income tax compliance for individuals, startups and established businesses.", "/services/#accounting"),
        ]),
    ], 16, 32)
    leaders = section("about-leaders", [
        heading("lead-h", "Meet Our Leaders", "h2", INK, 32, 40, "700", "", f, it, "center"),
        con("lead-row", {
            "content_width": "full",
            "flex_direction": "row",
            "flex_justify_content": "center",
            "flex_wrap": "wrap",
            "flex_gap": gap(28),
            "padding": pad0(),
        }, [
            con("lead-a", {"content_width": "full", "flex_direction": "column", "flex_align_items": "center", "flex_gap": gap(8), "width": {"unit": "%", "size": 40, "sizes": []}, "width_mobile": {"unit": "%", "size": 100, "sizes": []}}, [
                image_widget("lead-a-img", IMG + "Emrose-E-World-Logo-Final-scaled-e1772373098355-600x600.png", "Emrose E-World logo"),
                heading("lead-a-h", "Anthony E, Proprietor of Emrose E-World", "h3", INK, 22, 30, "700", "", f, it, "center"),
            ]),
            con("lead-b", {"content_width": "full", "flex_direction": "column", "flex_align_items": "center", "flex_gap": gap(8), "width": {"unit": "%", "size": 40, "sizes": []}, "width_mobile": {"unit": "%", "size": 100, "sizes": []}}, [
                image_widget("lead-b-img", ARIGHNI, "Arighni E-World logo"),
                heading("lead-b-h", "Rubini L, Proprietrix of Arighni E-World", "h3", INK, 22, 30, "700", "", f, it, "center"),
            ]),
        ]),
    ], 24, 24)
    clients = [
        "image_of_client-removebg-preview.png", "Picture1.png", "Picture3.png", "Picture4.png",
        "Picture5-2.jpg", "Picture6-2.jpg", "Picture7.png", "Picture8-2.jpg", "Picture9-2.jpg", "Picture10.png",
    ]
    logo_widgets = []
    for i, name in enumerate(clients):
        logo_widgets.append(con(uid("cl", str(i)), {
            "content_width": "full",
            "flex_align_items": "center",
            "flex_justify_content": "center",
            "padding": pad(12, 12, 12, 12),
            "width": {"unit": "%", "size": 20, "sizes": []},
            "width_tablet": {"unit": "%", "size": 33, "sizes": []},
            "width_mobile": {"unit": "%", "size": 50, "sizes": []},
            "border_border": "solid",
            "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
            "border_color": "#e6e9ef",
            "background_background": "classic",
            "background_color": "#FFFFFF",
        }, [image_widget(uid("cli", str(i)), IMG + name, "Client logo")]))
    client_sec = section("about-clients", [
        heading("cl-h", "Our Valued Clients", "h2", INK, 32, 40, "700", "", f, it, "center"),
        con("cl-grid", {
            "content_width": "full",
            "flex_direction": "row",
            "flex_wrap": "wrap",
            "flex_gap": gap(12),
            "padding": pad0(),
        }, logo_widgets),
    ], 24, 48)
    return page_doc("About Us", [who, cards, leaders, client_sec], ABOUT_CSS)


def html_list(items):
    lis = "".join(f"<li>{item}</li>" for item in items)
    return f"<ul>{lis}</ul>"


def svc_block(key, title, groups):
    els = [heading(uid(key, "h"), title, "h3", INK, 24, 32, "700")]
    for i, (sub, bullets) in enumerate(groups):
        els.append(heading(uid(key, "s", str(i)), sub, "h4", INK, 20, 28, "700"))
        els.append(text_editor(uid(key, "t", str(i)), html_list(bullets)))
    return els


def nav_card(key, title, url):
    return con(uid("navc", key), {
        "content_width": "full",
        "flex_align_items": "center",
        "flex_justify_content": "center",
        "padding": pad(18, 12, 18, 12),
        "width": {"unit": "%", "size": 25, "sizes": []},
        "width_tablet": {"unit": "%", "size": 50, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
        "background_background": "classic",
        "background_color": "#f3f4f6",
        "border_radius": {"unit": "px", "top": "8", "right": "8", "bottom": "8", "left": "8", "isLinked": True},
    }, [heading(uid("navc", key, "h"), title, "h3", INK, 18, 24, "700", url, align="center")])


def build_services():
    nav = section("svc-nav", [
        heading("svc-nav-h", "Services", "h1", INK, 32, 40, "700", align="center"),
        con("svc-nav-row", {
            "content_width": "full",
            "flex_direction": "row",
            "flex_wrap": "wrap",
            "flex_gap": gap(12),
            "padding": pad0(),
        }, [
            nav_card("1", "BIM Consulting Services", "#bim-consulting"),
            nav_card("2", "CAD Drafting Services", "#cad-drafting"),
            nav_card("3", "BIM Modeling Services", "#bim-modeling"),
            nav_card("4", "Deputation Services", "#deputation"),
        ]),
    ], 36, 16)

    bimc = section("bim-consulting", [
        heading("bimc-h", "BIM Consulting Services", "h2", INK, 32, 40, "700"),
        *svc_block("bimc-impl", "Implementation & Strategy", [(
            "Implementation & Strategy",
            [
                "<strong>BIM Setup:</strong> Transitioning your team from 2D CAD to 3D BIM workflows.",
                "<strong>Standards:</strong> Creating custom templates to keep projects organized.",
            ],
        )]),
        *svc_block("bimc-coord", "Coordination & Clash Detection", [(
            "Coordination & Clash Detection",
            [
                "<strong>Conflict Solving:</strong> Finding MEP and architectural overlaps (e.g., pipes hitting beams) before construction starts.",
                "<strong>Risk Reduction:</strong> Preventing expensive on-site rework by fixing issues in the digital model first.",
                "<strong>Coordination Meetings:</strong> Leading sessions to align all engineering disciplines.",
            ],
        )]),
        *svc_block("bimc-3d", "3D Modeling & Content Creation", [(
            "3D Modeling & Content Creation",
            [
                "<strong>Detailed Models:</strong> Creating high-accuracy models (LOD 100-500) for design or implementation.",
                "<strong>Product Modeling:</strong> Creating \"smart\" Revit families for manufacturers to get specified by their design team.",
                "<strong>Scan-to-BIM:</strong> Converting laser scans of existing buildings into editable 3D models.",
            ],
        )]),
        *svc_block("bimc-other", "Other Specialized Services", [(
            "Other Specialized Services",
            [
                "<strong>4D/5D BIM:</strong> Adding Time (schedules) and Cost (quantities/BOQ) to your 3D models.",
                "<strong>Facility Management:</strong> Preparing \"as-built\" models for long-term building maintenance.",
            ],
        )]),
    ], 28, 20, "bim-consulting", "#f8f9fb")

    cad = section("cad-drafting", [
        heading("cad-h", "CAD Drafting Services", "h2", INK, 32, 40, "700"),
        heading("cad-pip-h", "Piping", "h3", INK, 24, 32, "700"),
        text_editor("cad-pip", html_list([
            "<strong>Industrial &amp; Process Piping:</strong> Detailed layouts for chemical, oil, and gas systems.",
            "<strong>Piping &amp; Instrumentation (P&amp;ID):</strong> Accurate schematic diagrams showing the functional relationship between piping and components.",
            "<strong>Isometrics:</strong> Clear 3D-to-2D spool drawings for fabrication and installation.",
            "It also includes:",
            "Medical Gas",
            "Liquefied Petroleum Gas (LPG) storage &amp; distribution system",
            "Compressed Air",
            "Piped Natural Gas (PNG) distribution system",
            "High Speed Diesel (HSD) / Light Diesel oil (LDO) storage &amp; distribution system",
            "Waste oil collection &amp; distribution System",
            "Central Vacuum Cleaning System",
            "Other process liquid and gas, fuel distribution system",
        ])),
        heading("cad-ff-h", "Fire Fighting &amp; Protection System", "h3", INK, 24, 32, "700"),
        text_editor("cad-ff", html_list([
            "<strong>Sprinkler Layouts:</strong> Precise placement of sprinkler heads and pipe routing.",
            "<strong>Fire Alarm Systems:</strong> Drafting for smoke detectors, heat sensors, and manual call points.",
            "<strong>Pump Room Details:</strong> Comprehensive layouts for fire pumps and storage tanks.",
            "It also includes:",
            "External yard hydrant system",
            "Wet riser system",
            "Automatic sprinkler system",
            "High &amp; Medium velocity, Deluge water spray system",
            "Clean Agent gas suppression system",
            "Foam System",
            "Water mist System",
            "Nitrogen-injection system",
            "Water monitors",
            "Fire Extinguishers",
            "Signages",
            "Fire Detection &amp; Alarm system",
            "Life Safety",
        ])),
        heading("cad-hvac-h", "HVAC (Heating, Ventilation, and Air Conditioning)", "h3", INK, 24, 32, "700"),
        text_editor("cad-hvac", html_list([
            "<strong>Ducting Layouts:</strong> Detailed routing for supply, return, and exhaust air systems.",
            "<strong>Equipment Sizing:</strong> Drafting for AHUs, chillers, and FCUs according to heat load requirements.",
            "<strong>Sectional Views:</strong> Clear cross-sections to ensure clearance in ceiling voids.",
            "It also includes:",
            "HVAC Layout",
            "Plant room Layout",
            "HVAC Chilled water piping layout",
            "HVAC Chilled water schematic layout",
        ])),
        heading("cad-phe-h", "PHE (Plumbing &amp; Health Engineering)", "h3", INK, 24, 32, "700"),
        text_editor("cad-phe", html_list([
            "<strong>Water Supply:</strong> Detailed drawings for cold and hot water distribution.",
            "<strong>Drainage &amp; Sewerage:</strong> Layouts for soil, waste, and vent piping (SWR).",
            "<strong>Rainwater Harvesting:</strong> Schematic designs for storm-water management.",
            "It also includes:",
            "Roof Drainage Layout.",
            "Internal and External Water supply Layout.",
            "Internal and External Sewerage system layout",
            "Irrigation Layout",
            "Storm water layout",
            "Water supply and drainage Schematic Layout",
        ])),
        heading("cad-elv-h", "Electrical / ELV (Extra Low Voltage)", "h3", INK, 24, 32, "700"),
        text_editor("cad-elv", html_list([
            "<strong>Power &amp; Lighting:</strong> Comprehensive plans for sockets, switches, and lighting fixtures.",
            "<strong>Single Line Diagrams (SLD):</strong> Clear electrical distribution schematics.",
            "<strong>ELV Systems:</strong> Specialized drafting for CCTV, Data/Voice, PA systems, and Access Control.",
            "Electrical also includes:",
            "HV/LV schematic Drawing",
            "Cable Tray",
            "Lighting Layout",
            "Small Power Layout",
            "Equipment Layout",
            "HV/LV containment and Trunking system Layout",
            "Earthing Layout",
            "Earthing Schematic",
            "Lightning Protection system layout",
            "ELV also includes:",
            "Data &amp; Voice Layout",
            "BMS System Layout",
            "Raceway Layout",
            "Security system Layout",
            "PA system Layout",
            "Fire Alarm system layout",
            "Schematic Diagram (CCTV, BMS, Data voice &amp; PA system)",
        ])),
        heading("cad-arch-h", "Architectural", "h3", INK, 24, 32, "700"),
        text_editor("cad-arch", html_list([
            "<strong>Floor Plans &amp; Elevations:</strong> Detailed 2D blueprints for construction.",
            "<strong>Construction Documentation:</strong> Complete \"For Construction\" (IFC) drawing sets.",
            "<strong>Interior Fit-outs:</strong> Precise detailing for cabinetry, flooring, and false ceilings.",
        ])),
        heading("cad-str-h", "Structural", "h3", INK, 24, 32, "700"),
        text_editor("cad-str", html_list([
            "<strong>General Arrangement (GA):</strong> Layouts for beams, columns, and foundations.",
            "<strong>Reinforcement Detailing:</strong> Accurate rebar schedules and RC detailing.",
            "<strong>Steel Fabrication:</strong> Detailed shop drawings for steel structures and connections.",
        ])),
    ], 28, 20, "cad-drafting")

    bimm = section("bim-modeling", [
        heading("bimm-h", "BIM Modeling Services", "h2", INK, 32, 40, "700"),
        heading("bimm-pip-h", "Piping", "h3", INK, 24, 32, "700"),
        text_editor("bimm-pip", html_list([
            "<strong>Process &amp; Industrial:</strong> 3D modeling for detailed layouts for chemical, oil, and gas systems.",
            "<strong>Spool Drawings:</strong> Automated extraction of spool sheets for off-site pre-fabrication.",
            "<strong>Support Modeling:</strong> Accurate placement of hangers and supports according to thermal expansion and stress analysis.",
            "It also Includes:",
            "Medical Gas",
            "Liquefied Petroleum Gas (LPG) storage &amp; distribution system",
            "Compressed Air",
            "Piped Natural Gas (PNG) distribution system",
            "High Speed Diesel (HSD) / Light Diesel oil (LDO) storage &amp; distribution system",
            "Waste oil collection &amp; distribution System",
            "Central Vacuum Cleaning System",
            "Other process liquid and gas, fuel distribution system",
        ])),
        heading("bimm-ff-h", "Fire Fighting &amp; Protection System", "h3", INK, 24, 32, "700"),
        text_editor("bimm-ff", html_list([
            "<strong>Wet &amp; Dry Systems:</strong> Full 3D routing of sprinkler networks, hydrants, and hose reels.",
            "<strong>Hydraulic Coordination:</strong> Modeling pump rooms with all valves and sensors to ensure maintenance access.",
            "<strong>Safety Compliance:</strong> Ensuring all head placements meet NFPA or local fire codes through spatial validation.",
            "It also Includes",
            "External yard hydrant system",
            "Wet riser system",
            "Automatic sprinkler system",
            "High &amp; Medium velocity, Deluge water spray system",
            "Clean Agent gas suppression system",
            "Foam System",
            "Water mist System",
            "Nitrogen-injection system",
            "Water monitors",
            "Fire Extinguishers",
            "Signages",
            "Fire Detection &amp; Alarm system",
            "Life Safety",
        ])),
        heading("bimm-hvac-h", "HVAC", "h3", INK, 24, 32, "700"),
        text_editor("bimm-hvac", html_list([
            "<strong>Ductwork Modeling:</strong> High-detail 3D routing for supply, return, and exhaust air including all dampers and diffusers.",
            "<strong>Mechanical Rooms:</strong> 3D layouts for Chillers, AHUs, and Cooling Towers with required service clearances.",
            "<strong>Insulation &amp; Lining:</strong> Visualizing insulation thickness to ensure no \"soft clashes\" occur in tight ceiling spaces.",
            "It also Includes:",
            "Ducts",
            "Chilled Water Piping",
            "Mechanical Equipments",
        ])),
        heading("bimm-phe-h", "PHE / Plumbing &amp; Sanitary", "h3", INK, 24, 32, "700"),
        text_editor("bimm-phe", html_list([
            "<strong>Gravity &amp; Pressure Systems:</strong> Accurate slope modeling for soil and waste pipes to ensure proper flow.",
            "<strong>Water Distribution:</strong> 3D layouts for domestic hot and cold water, including filtration and booster systems.",
            "<strong>Modular Toilets:</strong> Standardized 3D kits for rapid bathroom assembly and piping connection.",
            "It also Includes:",
            "Water Supply",
            "Sanitary Sewer System",
            "Stormwater",
            "Treatment Plants",
        ])),
        heading("bimm-elv-h", "Electrical / ELV", "h3", INK, 24, 32, "700"),
        text_editor("bimm-elv", html_list([
            "<strong>Containment Modeling:</strong> 3D routing of cable trays, ladders, and trunking to avoid structural conflicts.",
            "<strong>Equipment Placement:</strong> Precise location of panels, transformers, and switchgear with clearance zones.",
            "<strong>ELV Systems:</strong> Modeling for security (CCTV), data, and fire alarm conduits to ensure a tidy, organized installation.",
            "It also includes:",
            "Cable Tray",
            "Lighting &amp; Power Distribution",
            "Electrical room",
        ])),
    ], 28, 20, "bim-modeling", "#f8f9fb")

    dep = section("deputation", [
        heading("dep-h", "Deputation Services", "h2", INK, 32, 40, "700"),
        text_editor("dep-p1", "<p>We specialize in providing skilled manpower deputation services for BIM Modellers, CAD Draughtsmen, and Design professionals. Our expertise covers recruitment, selection, and deputation for both local and international projects.</p>"),
        heading("dep-key", "Key services include:", "h3", INK, 24, 32, "700"),
        text_editor("dep-list", "<ol><li>Talent pipelining of qualified BIM Modellers with expertise in Revit, Navisworks, and other BIM software.</li><li>Providing experienced CAD Draughtsmen skilled in detailed drawings, AutoCAD and related drafting software.</li><li>Deploying proficient Designers adept in MEP design, architectural and structural</li></ol>"),
        text_editor("dep-p2", "<p>We facilitate deputations locally within India as well as abroad, ensuring that our clients receive competent and reliable manpower to meet their project demands. Our comprehensive screening and assessment process guarantees that candidates match your technical and professional requirements. Partner with us to streamline your workforce outsourcing for BIM and CAD projects and gain access to top talent for temporary or long-term deputations.</p>"),
    ], 28, 20, "deputation")

    acc = section("accounting", [
        heading("acc-h", "Accounting &amp; Taxation Services", "h2", INK, 32, 40, "700"),
        image_widget("acc-img", IMG + "Gemini_Generated_Image_8979pb8979pb8979-scaled.png", "Accounting & Taxation"),
        heading("acc-bk-h", "Bookkeeping &amp; Accounting Services", "h3", INK, 24, 32, "700"),
        text_editor("acc-bk", html_list([
            "<strong>Full-Charge Bookkeeping:</strong> Comprehensive management of your business accounts.",
            "<strong>General Ledger &amp; Financial Statements:</strong> Preparation and maintenance of ledgers and statements for accurate financial tracking.",
            "<strong>Accounting System Setup:</strong> Efficient implementation for new businesses.",
            "<strong>Regular Financial Reporting:</strong> Monthly, quarterly, and annual statements.",
            "<strong>Accounts Finalization:</strong> Preparation and finalization from incomplete records.",
            "<strong>Account Reconciliation:</strong> Detailed monthly, quarterly, and annual bank reconciliations.",
        ])),
        heading("acc-fr-h", "Financial Reporting", "h3", INK, 24, 32, "700"),
        text_editor("acc-fr", html_list([
            "<strong>Annual Financial Statements:</strong> Balance Sheet, Income Statement, Owner Equity Reports, and Cash Flows.",
            "<strong>Sub-Ledgers and Journals:</strong> Maintenance and periodic updates.",
            "<strong>Audit-Ready Schedules:</strong> Preparation of statements and schedules for statutory audit.",
        ])),
        heading("acc-tax-h", "Tax Planning &amp; Returns", "h3", INK, 24, 32, "700"),
        text_editor("acc-tax", html_list([
            "<strong>Tax Planning:</strong> Minimize liability and maximize deductions through sound investment strategies.",
            "<strong>Direct Tax Filing:</strong> Income tax filing for individuals, proprietorships, partnerships, and companies. All account statements and Saral copies provided post-filing.",
            "<strong>Indirect Tax (GST):</strong> Complete GST compliance - timely data verification, filing (GSTR 1, 3B, 2A, 2B), and immediate return delivery.",
            "<strong>Return Preparation:</strong> Income tax returns prepared and filed with complete supporting documentation.",
        ])),
        heading("acc-loan-h", "Financial Accounting for Loan Processing", "h3", INK, 24, 32, "700"),
        text_editor("acc-loan", html_list([
            "<strong>CMA &amp; Projections:</strong> Preparation with multi-year forecasts.",
            "<strong>Bank Documentation:</strong> Request letters, forms, and submissions for banks/NBFCs.",
            "<strong>Stock &amp; Debtor Statements:</strong> Month-on-month and quarter/half-yearly FFR compliance.",
            "<strong>Bank Renewal Support:</strong> Timely reminders and renewal requests.",
        ])),
        heading("acc-reg-h", "Other Related Registrations &amp; Services", "h3", INK, 24, 32, "700"),
        text_editor("acc-reg", html_list([
            "<strong>Company Incorporations:</strong> Fast-track business setup processes.",
            "<strong>MSME Registration:</strong> For micro, small, and medium enterprises.",
            "<strong>GST &amp; TAN Registration:</strong> Seamless, guided process.",
            "<strong>PAN Card Assistance:</strong> End-to-end application support.",
            "<strong>Digital Signature (DSC) Registration.</strong>",
        ])),
    ], 28, 20, "accounting", "#f8f9fb")

    enq = section("mep-enquiry", [
        heading("mep-h", "MEP Drawing Enquiry", "h2", INK, 32, 40, "700"),
        text_editor("mep-p", "<p>MEP Drawing Requirement — send the discipline, drawing requirement and any supporting files.</p>"),
        form_widget("mep"),
    ], 28, 48, "mep-enquiry")

    return page_doc("Services", [nav, bimc, cad, bimm, dep, acc, enq])


def vacancy_card(key, title, discipline, software, location, description, status):
    return con(uid("vac", key), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_gap": gap(4),
        "padding": pad(12, 14, 12, 14),
        "border_border": "solid",
        "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
        "border_color": "#e6e9ef",
        "background_background": "classic",
        "background_color": "#FFFFFF",
    }, [
        heading(uid("vac", key, "t"), title, "h3", INK, 20, 26, "700"),
        text_editor(uid("vac", key, "d"), f"<p><strong>Discipline:</strong> {discipline}<br><strong>Software:</strong> {software}<br><strong>Location:</strong> {location}<br><strong>Vacancy status:</strong> {status}</p>"),
        text_editor(uid("vac", key, "x"), f"<p>{description}</p>"),
        text_editor(uid("vac", key, "a"), "<p><strong>Apply:</strong> Use the form on this page.</p>"),
    ])


def build_careers():
    left = con(uid("car", "left"), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_gap": gap(10),
        "padding": pad0(),
        "width": {"unit": "%", "size": 54, "sizes": []},
        "width_tablet": {"unit": "%", "size": 100, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
    }, [
        heading("car-h", "Career Opportunities", "h1", INK, 32, 40, "700"),
        text_editor("car-p", "<p>Explore our current openings and apply for the role that best matches your experience and expertise.</p>"),
        vacancy_card("bim", "BIM Modeler", "Piping / HVAC / Fire / PHE / Electrical/ELV", "Revit", "On-Site", "Editable vacancy for BIM Modellers.", "Open"),
        vacancy_card("cad", "CAD Draughtsman", "Architectural/Structural / MEP", "AutoCAD", "On-Site", "Editable vacancy for CAD Draughtsmen.", "Open"),
        vacancy_card("des", "Designer Professional", "MEP design, architectural and structural", "Revit / AutoCAD", "On-Site", "Editable vacancy for Design professionals.", "Open"),
    ])
    right = con(uid("car", "right"), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_gap": gap(10),
        "padding": pad(16, 16, 16, 16),
        "width": {"unit": "%", "size": 46, "sizes": []},
        "width_tablet": {"unit": "%", "size": 100, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
        "background_background": "classic",
        "background_color": "#f8f9fb",
        "border_radius": {"unit": "px", "top": "8", "right": "8", "bottom": "8", "left": "8", "isLinked": True},
    }, [
        heading("car-form-h", "Job Application Form", "h2", INK, 24, 30, "700"),
        form_widget("career"),
    ])
    wrap = con(uid("car", "wrap"), {
        "content_width": "boxed",
        "boxed_width": box(1280),
        "flex_direction": "row",
        "flex_align_items": "stretch",
        "flex_wrap": "wrap",
        "flex_gap": gap(20),
        "padding": pad(28, 22, 28, 22),
        "custom_css": "selector { min-height: calc(100vh - 96px); }",
    }, [left, right], inner=False)
    return page_doc("Career Corner", [wrap])


def project_card(key, src, title=""):
    els = [image_widget(uid("pj", key, "img"), src, title or "Project photograph")]
    if title:
        els.append(heading(uid("pj", key, "t"), title, "h4", INK, 18, 24, "700", align="center"))
    return con(uid("pj", key), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_gap": gap(8),
        "padding": pad(0, 0, 8, 0),
        "width": {"unit": "%", "size": 50, "sizes": []},
        "width_tablet": {"unit": "%", "size": 50, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
    }, els)


def project_group(cid, title, subtitle, files, named=None):
    cards = []
    if named:
        for i, (src, label) in enumerate(named):
            cards.append(project_card(f"{cid}{i}", IMG + src, label))
    else:
        for i, src in enumerate(files):
            cards.append(project_card(f"{cid}{i}", IMG + src))
    els = [heading(uid("pg", cid, "h"), title, "h2", INK, 28, 36, "700")]
    if subtitle:
        els.append(text_editor(uid("pg", cid, "s"), f"<p>{subtitle}</p>"))
    els.append(con(uid("pg", cid, "grid"), {
        "content_width": "full",
        "flex_direction": "row",
        "flex_wrap": "wrap",
        "flex_gap": gap(12),
        "padding": pad0(),
    }, cards))
    return section(uid("pg", cid), els, 20, 16)


def build_projects():
    content = [
        section("proj-intro", [heading("proj-h", "OUR PROJECT PORTFOLIO", "h1", INK, 32, 40, "700")], 28, 8),
        project_group("sul1", "SULURPET", "", [
            "Picture4.jpg", "Picture2.jpg", "Picture3.jpg", "Picture5.jpg",
            "Picture1-1.jpg", "Picture7-1.jpg", "Picture6-1.jpg",
        ]),
        project_group("mum", "MUMBAI", "Pump Room Project", [
            "Picture19.jpg", "Picture9.jpg", "Picture14.jpg", "Picture16.jpg",
            "Picture12.jpg", "Picture11.jpg", "Picture13.jpg", "Picture17.jpg",
            "Picture18.jpg", "Picture15.jpg", "Picture8.jpg", "Picture10.jpg",
        ]),
        project_group("myl", "MYLAPORE", "", ["Picture21.jpg", "Picture22.jpg"]),
        project_group("tn", "T NAGAR", "", [], named=[
            ("Picture23-1.jpg", "2D & 3D Achitecture & MEP - Eagle View"),
            ("Picture25.jpg", "2D & 3D Achitecture & MEP - Front View"),
        ]),
        project_group("fin", "FINALIZED TECHNICAL MEP DRAWINGS & RENDERED MODEL VIEWS", "", [
            "Picture26-1.png", "Picture27.png", "Picture28.png", "Picture29.png",
        ]),
    ]
    return page_doc("Projects", content)


def product_card(key, title, slug, img, price, sale):
    return con(uid("pr", key), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_gap": gap(8),
        "padding": pad(12, 12, 16, 12),
        "width": {"unit": "%", "size": 33, "sizes": []},
        "width_tablet": {"unit": "%", "size": 50, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
        "border_border": "solid",
        "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
        "border_color": "#e6e9ef",
    }, [
        image_widget(uid("pr", key, "img"), IMG + img, title),
        heading(uid("pr", key, "h"), title, "h3", INK, 20, 26, "700", f"/{slug}/"),
        text_editor(uid("pr", key, "p"), f"<p>{sale} {price}</p>"),
        btn(uid("pr", key, "b"), "View details", f"/{slug}/"),
    ])


def build_shop():
    products = [
        ("north", "North Facing Residential Plan", "north-facing-residential-plan", "North-Facing.png", "₹450.00", "₹400.00"),
        ("south", "South Facing Residential Plan", "south-facing-residential-plan", "South-Facing.png", "₹350.00", "₹300.00"),
        ("west", "West Facing Residential Plan", "west-facing-residential-plan", "West-Facing.png", "₹350.00", "₹300.00"),
        ("east", "East Facing Residential Plan", "east-facing-residential-plan", "East-Facing.png", "₹350.00", "₹300.00"),
        ("first", "First Floor Residential Plan", "first-floor-residential-plan", "First-Floor.png", "₹250.00", "₹200.00"),
    ]
    cards = [product_card(*p) for p in products]
    hero = section("shop-hero", [
        heading("shop-h", "Shop", "h1", INK, 32, 40, "700"),
        text_editor("shop-p", "<p>Emrose E-World delivers precision-driven BIM engineering and reliable accounting solutions for modern businesses.</p>"),
    ], 28, 8)
    grid = section("shop-grid", [
        con("shop-row", {
            "content_width": "full",
            "flex_direction": "row",
            "flex_wrap": "wrap",
            "flex_gap": gap(16),
            "padding": pad0(),
        }, cards),
    ], 8, 40)
    return page_doc("Shop", [hero, grid])


def dump(name, data):
    path = OUT / name
    path.write_text(json.dumps(data), encoding="utf-8")
    print(name, path.stat().st_size)
    return path


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    dump("header.json", build_header())
    dump("footer.json", build_footer())
    dump("home.json", build_home())
    dump("about-us.json", build_about())
    dump("services.json", build_services())
    dump("career-corner.json", build_careers())
    dump("projects.json", build_projects())
    dump("shop.json", build_shop())
    print("done", OUT)


if __name__ == "__main__":
    main()
