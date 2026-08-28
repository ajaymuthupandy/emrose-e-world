"""Prepare native Elementor Pro JSON (no HTML widgets) for demo-site.local."""
from __future__ import annotations

import copy
import hashlib
import json
import os
from pathlib import Path

SRC = Path(r"D:\Emrose\elementor-templates")
OUT = Path(r"C:\Users\anura\Local Sites\demo-site\app\public\wp-content\uploads\emrose-ref\native")
IMG = "/wp-content/uploads/emrose-ref/assets/img/"
LOGO = IMG + "Emrose-E-World-Logo-Final-scaled-e1772373098355.png"
VERCEL = "https://emrose-clone.vercel.app/assets/img/"

PAGES = [
    ("Home.json", "home"),
    ("About Us.json", "about-us"),
    ("Career Corner.json", "career-corner"),
    ("Projects.json", "projects"),
    ("Services.json", "services"),
    ("Shop.json", "shop"),
    ("Contact.json", "contact"),
    ("Terms and Conditions.json", "terms-and-conditions"),
    ("Privacy Policy.json", "privacy-policy"),
    ("Cart.json", "cart"),
    ("North Facing Residential Plan.json", "north-facing-residential-plan"),
    ("South Facing Residential Plan.json", "south-facing-residential-plan"),
    ("West Facing Residential Plan.json", "west-facing-residential-plan"),
    ("East Facing Residential Plan.json", "east-facing-residential-plan"),
    ("First Floor Residential Plan.json", "first-floor-residential-plan"),
]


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


def heading(hid, title, tag="h4", color="#111827", size=15, link=""):
    s = {
        "title": title,
        "header_size": tag,
        "title_color": color,
        "typography_typography": "custom",
        "typography_font_family": "Open Sans",
        "typography_font_size": {"unit": "px", "size": size, "sizes": []},
        "typography_font_weight": "700",
        "typography_line_height": {"unit": "px", "size": size + 6, "sizes": []},
    }
    if link:
        s["link"] = {"url": link, "is_external": "", "nofollow": ""}
    return widget(hid, "heading", s)


def text_editor(tid, html, color="#475467", size=14):
    return widget(tid, "text-editor", {
        "editor": html,
        "text_color": color,
        "typography_typography": "custom",
        "typography_font_family": "Montserrat",
        "typography_font_size": {"unit": "px", "size": size, "sizes": []},
        "typography_line_height": {"unit": "px", "size": size + 8, "sizes": []},
    })


def icon_list(lid, items, color="#475467", size=14):
    rows = []
    for i, item in enumerate(items):
        if isinstance(item, (list, tuple)):
            text, url = item[0], item[1]
        else:
            text, url = item, ""
        row = {
            "text": text,
            "_id": uid(lid, str(i)),
            "selected_icon": {"value": "", "library": ""},
        }
        if url:
            row["link"] = {"url": url, "is_external": "", "nofollow": ""}
        rows.append(row)
    return widget(lid, "icon-list", {
        "icon_list": rows,
        "text_color": color,
        "icon_typography_typography": "custom",
        "icon_typography_font_family": "Montserrat",
        "icon_typography_font_size": {"unit": "px", "size": size, "sizes": []},
        "icon_typography_font_weight": "400",
        "icon_typography_line_height": {"unit": "px", "size": size + 10, "sizes": []},
        "space_between": {"unit": "px", "size": 6, "sizes": []},
        "custom_css": "selector .elementor-icon-list-icon { display: none; }",
    })


def mega_col(key, title, url, items):
    return con(uid(key, "col"), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_gap": gap(8),
        "padding": pad0(),
        "width": {"unit": "%", "size": 25, "sizes": []},
    }, [
        heading(uid(key, "h"), title, "h4", "#111827", 15, url),
        icon_list(uid(key, "list"), items, "#475467", 14),
    ])


def empty_drop(title):
    return con(uid("empty", title), {
        "content_width": "full",
        "_title": title,
        "padding": pad0(),
    }, [])


def form_widget(kind: str):
    if kind == "contact":
        fields = [
            {"custom_id": "name", "field_type": "text", "field_label": "Name", "required": "true", "width": "50", "_id": uid("c", "name")},
            {"custom_id": "email", "field_type": "email", "field_label": "Email", "required": "true", "width": "50", "_id": uid("c", "email")},
            {"custom_id": "phone", "field_type": "tel", "field_label": "Phone", "width": "100", "_id": uid("c", "phone")},
            {"custom_id": "subject", "field_type": "text", "field_label": "Subject", "width": "100", "_id": uid("c", "subject")},
            {"custom_id": "message", "field_type": "textarea", "field_label": "Message", "required": "true", "width": "100", "_id": uid("c", "msg")},
        ]
        subject = "New contact from Emrose E-World website"
        name = "Contact Form"
    else:
        fields = [
            {"custom_id": "name", "field_type": "text", "field_label": "Name", "required": "true", "width": "50", "_id": uid("s", "name")},
            {"custom_id": "email", "field_type": "email", "field_label": "Email", "required": "true", "width": "50", "_id": uid("s", "email")},
            {"custom_id": "phone", "field_type": "tel", "field_label": "Phone", "width": "100", "_id": uid("s", "phone")},
            {"custom_id": "message", "field_type": "textarea", "field_label": "Message", "required": "true", "width": "100", "_id": uid("s", "msg")},
        ]
        subject = "Services enquiry from Emrose E-World"
        name = "Services Form"
    return widget(uid("form", kind), "form", {
        "form_name": name,
        "form_fields": fields,
        "submit_button_text": "Submit",
        "button_text": "Submit",
        "submit_actions": ["email"],
        "email_to": "gmroseeworld@gmail.com",
        "email_subject": subject,
        "button_background_color": "#3A5BCC",
        "button_text_color": "#FFFFFF",
        "button_background_hover_color": "#2f4bab",
        "button_border_radius": {"unit": "px", "top": "4", "right": "4", "bottom": "4", "left": "4", "isLinked": True},
        "button_text_padding": {"unit": "px", "top": "12", "right": "24", "bottom": "12", "left": "24", "isLinked": False},
        "field_background_color": "#FFFFFF",
        "field_border_color": "#d5dbe6",
        "field_border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
        "field_border_radius": {"unit": "px", "top": "4", "right": "4", "bottom": "4", "left": "4", "isLinked": True},
    })


def google_maps_widget():
    return widget(uid("maps"), "google_maps", {
        "address": "No. 12, Surapet Main Road, Vinayagapuram, Chennai 600099",
        "zoom": {"size": 16},
        "height": {"size": 420, "unit": "px"},
    })


def replace_html(node):
    if isinstance(node, list):
        return [replace_html(n) for n in node]
    if not isinstance(node, dict):
        return node
    if node.get("widgetType") == "html":
        html = node.get("settings", {}).get("html", "")
        if "google.com/maps" in html or "<iframe" in html:
            return google_maps_widget()
        if "<form" in html:
            return form_widget("contact" if "Contact Us" in html or "New contact" in html else "services")
        return node
    out = dict(node)
    if "elements" in out:
        out["elements"] = replace_html(out["elements"])
    if "content" in out and isinstance(out["content"], list):
        out["content"] = replace_html(out["content"])
    return out


def rewrite_urls(obj):
    raw = json.dumps(obj)
    raw = raw.replace(VERCEL, IMG)
    return json.loads(raw)


def build_header():
    items_meta = [
        {"title": "About Us", "url": "/about-us/", "drop": False},
        {"title": "Careers", "url": "/career-corner/", "drop": False},
        {"title": "Projects", "url": "/projects/", "drop": False},
        {"title": "Services", "url": "/services/", "drop": True},
        {"title": "Shop", "url": "/shop/", "drop": False},
    ]
    menu_items = []
    children = []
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
                "flex_gap": gap(20),
                "padding": pad(18, 22, 18, 22),
                "background_background": "classic",
                "background_color": "#FFFFFF",
                "border_border": "solid",
                "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
                "border_color": "rgba(16,24,40,0.08)",
                "border_radius": {"unit": "px", "top": "14", "right": "14", "bottom": "14", "left": "14", "isLinked": True},
                "box_shadow_box_shadow_type": "yes",
                "box_shadow_box_shadow": {
                    "horizontal": 0, "vertical": 14, "blur": 30, "spread": 0,
                    "color": "rgba(16,24,40,0.06)"
                },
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
                mega_col("dep", "Deputation Services", "/services/#deputation-services", [
                    "BIM Modeler", "CAD Draughtsman", "Designer Professional",
                ]),
            ]))
        else:
            children.append(empty_drop(item["title"]))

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
        "menu_item_title_typography_font_family": "Open Sans",
        "menu_item_title_typography_font_size": {"unit": "px", "size": 17, "sizes": []},
        "menu_item_title_typography_font_weight": "600",
        "menu_item_title_typography_line_height": {"unit": "em", "size": 1.2, "sizes": []},
        "menu_item_title_text_color_normal": "#20293a",
        "menu_item_title_text_color_hover": "#3154e8",
        "menu_item_title_text_color_active": "#3154e8",
        "menu_item_title_padding": {"unit": "px", "top": "12", "right": "18", "bottom": "12", "left": "18", "isLinked": False},
        "menu_item_title_border_radius": {"unit": "px", "top": "12", "right": "12", "bottom": "12", "left": "12", "isLinked": True},
        "menu_item_title_background_color_hover_background": "classic",
        "menu_item_title_background_color_hover_color": "rgba(49, 84, 232, 0.07)",
        "item_position_horizontal": "center",
    })
    mega["elements"] = children

    logo = widget(uid("logo"), "image", {
        "image": {"url": LOGO, "id": "", "alt": "Emrose E-World Logo", "source": "url", "size": ""},
        "image_size": "full",
        "align": "left",
        "width": {"unit": "px", "size": 56, "sizes": []},
        "height": {"unit": "px", "size": 56, "sizes": []},
        "image_border_radius": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True},
        "link_to": "custom",
        "link": {"url": "/", "is_external": "", "nofollow": ""},
        "_margin": pad0(),
        "_padding": pad0(),
    })

    cta = widget(uid("cta"), "button", {
        "text": "Contact Us",
        "link": {"url": "/contact/", "is_external": "", "nofollow": ""},
        "align": "right",
        "background_color": "#3d63ff",
        "background_color_b": "#2343cb",
        "background_background": "gradient",
        "background_gradient_type": "linear",
        "background_gradient_angle": {"unit": "deg", "size": 135, "sizes": []},
        "button_text_color": "#FFFFFF",
        "hover_color": "#FFFFFF",
        "button_background_hover_color": "#2343cb",
        "typography_typography": "custom",
        "typography_font_family": "Open Sans",
        "typography_font_size": {"unit": "px", "size": 15, "sizes": []},
        "typography_font_weight": "700",
        "typography_line_height": {"unit": "em", "size": 1, "sizes": []},
        "border_radius": {"unit": "px", "top": "14", "right": "14", "bottom": "14", "left": "14", "isLinked": True},
        "button_padding": {"unit": "px", "top": "14", "right": "24", "bottom": "14", "left": "24", "isLinked": False},
        "button_box_shadow_box_shadow_type": "yes",
        "button_box_shadow_box_shadow": {
            "horizontal": 0, "vertical": 12, "blur": 25, "spread": 0,
            "color": "rgba(35, 67, 203, 0.24)",
        },
        "_margin": pad0(),
        "_padding": pad0(),
    })

    header_css = """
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
  gap: 24px;
}
selector > .e-con-inner > .e-con:nth-child(1),
selector > .e-con-inner > .e-con:nth-child(3) {
  flex: 0 0 auto !important;
  width: auto !important;
  max-width: none !important;
}
selector > .e-con-inner > .e-con:nth-child(2) {
  flex: 1 1 auto !important;
  width: auto !important;
  max-width: none !important;
  min-width: 0;
  align-items: center;
  justify-content: center;
}
selector .elementor-widget-image,
selector .elementor-widget-image .elementor-widget-container {
  margin: 0;
  padding: 0;
  line-height: 0;
}
selector .elementor-widget-image img {
  display: block;
  height: 56px !important;
  width: auto !important;
  max-width: none;
  object-fit: contain;
}
selector .elementor-button {
  min-width: 160px;
  padding: 14px 24px !important;
  line-height: 1 !important;
  display: inline-flex !important;
  align-items: center;
  justify-content: center;
  box-shadow: 0 12px 25px rgba(35, 67, 203, 0.24);
  background-image: linear-gradient(135deg, #3d63ff 0%, #2343cb 100%) !important;
}
selector .e-n-menu-heading {
  justify-content: center;
}
selector .e-n-menu-title {
  border-radius: 12px;
}
selector .e-n-menu-title-text {
  font-family: "Open Sans", sans-serif !important;
  font-size: 17px !important;
  font-weight: 600 !important;
  line-height: 1.2 !important;
  color: #20293a;
}
selector .e-n-menu-item {
  position: relative !important;
  overflow: visible;
}
selector .e-n-menu-content {
  left: 50% !important;
  right: auto !important;
  width: min(980px, calc(100vw - 70px)) !important;
  max-width: min(980px, calc(100vw - 70px)) !important;
  transform: translateX(-50%) !important;
}
selector .e-n-menu-content > .e-con {
  left: 0 !important;
  width: 100% !important;
  max-width: 100% !important;
  transform: none !important;
  position: relative !important;
}
""".strip()

    bar = con(uid("hdr-bar"), {
        "content_width": "boxed",
        "boxed_width": box(1280),
        "flex_direction": "row",
        "flex_align_items": "center",
        "flex_justify_content": "space-between",
        "flex_gap": gap(24),
        "min_height": {"unit": "px", "size": 96, "sizes": []},
        "padding": pad0(),
        "background_background": "classic",
        "background_color": "rgba(255,255,255,0.96)",
        "sticky": "top",
        "sticky_offset": 0,
        "custom_css": header_css,
    }, [
        con(uid("logo-wrap"), {
            "content_width": "full",
            "flex_direction": "row",
            "flex_align_items": "center",
            "flex_justify_content": "flex-start",
            "padding": pad0(),
            "flex_gap": gap(0),
            "flex_grow": 0,
            "flex_shrink": 0,
        }, [logo]),
        con(uid("nav-wrap"), {
            "content_width": "full",
            "flex_direction": "row",
            "flex_align_items": "center",
            "flex_justify_content": "center",
            "flex_grow": 1,
            "padding": pad0(),
            "flex_gap": gap(0),
        }, [mega]),
        con(uid("cta-wrap"), {
            "content_width": "full",
            "flex_direction": "row",
            "flex_align_items": "center",
            "flex_justify_content": "flex-end",
            "padding": pad0(),
            "flex_gap": gap(0),
            "flex_grow": 0,
            "flex_shrink": 0,
        }, [cta]),
    ], inner=False)

    return {
        "title": "EMROSE — Header",
        "type": "header",
        "page_settings": {"hide_title": "yes"},
        "content": [bar],
    }


def patch_footer(data):
    data = copy.deepcopy(data)
    data["title"] = "EMROSE — Footer"
    data["page_settings"]["custom_css"] = (
        "selector { background: linear-gradient(180deg,#081224 0%,#0b1730 50%,#0d1b36 100%) !important; }"
    )

    def rec(n):
        if isinstance(n, list):
            return [rec(x) for x in n]
        if not isinstance(n, dict):
            return n
        s = n.get("settings")
        if isinstance(s, dict):
            if s.get("background_color") == "#343a40":
                s["background_color"] = "#081224"
            if n.get("widgetType") == "heading" and s.get("title_color") in ("#FFFFFF", None):
                s["title_color"] = "#FFFFFF"
            if n.get("widgetType") == "text-editor" and s.get("text_color") in ("#000000", "#414a57"):
                s["text_color"] = "#c9d6e6"
            if n.get("widgetType") == "heading":
                s["title_color"] = "#FFFFFF"
        if "elements" in n:
            n["elements"] = rec(n["elements"])
        return n

    data["content"] = rec(data["content"])

    socials = widget(uid("footer", "socials"), "social-icons", {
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
        "icon_size": {"unit": "px", "size": 14, "sizes": []},
    })
    bottom = con(uid("footer-bottom"), {
        "content_width": "full",
        "flex_direction": "row",
        "flex_align_items": "center",
        "flex_justify_content": "space-between",
        "flex_gap": gap(16),
        "padding": pad(8, 0, 0, 0),
        "width": {"unit": "%", "size": 100, "sizes": []},
        "border_border": "solid",
        "border_width": {"unit": "px", "top": "1", "right": "0", "bottom": "0", "left": "0", "isLinked": False},
        "border_color": "rgba(255,255,255,0.12)",
    }, [
        data["content"][0]["elements"].pop(),
        socials,
    ])
    data["content"][0]["elements"].append(bottom)
    return data


def typo(family, size, lh, weight="400", spacing=None, transform=""):
    s = {
        "typography_typography": "custom",
        "typography_font_family": family,
        "typography_font_size": {"unit": "px", "size": size, "sizes": []},
        "typography_font_weight": weight,
        "typography_line_height": {"unit": "px", "size": lh, "sizes": []},
    }
    if spacing is not None:
        s["typography_letter_spacing"] = {"unit": "em", "size": spacing, "sizes": []}
    if transform:
        s["typography_text_transform"] = transform
    return s


def h2_center(hid, title):
    s = {
        "title": title,
        "header_size": "h2",
        "align": "center",
        "title_color": "#000000",
        "_margin": pad(0, 0, 0, 0),
        "custom_css": "selector .elementor-heading-title { margin: 0; }",
    }
    s.update(typo("Open Sans", 48, 56, "700", -0.02))
    return widget(hid, "heading", s)


def body_center(tid, html, size=18, lh=30, color="#55606f", weight="400", spacing=None, transform="", mb=0):
    s = {
        "editor": html,
        "align": "center",
        "text_color": color,
        "_margin": pad(0, 0, mb, 0),
        "custom_css": "selector p { margin: 0; }",
    }
    s.update(typo("Montserrat", size, lh, weight, spacing, transform))
    return widget(tid, "text-editor", s)


def section_box(cid, top, bottom, elements, gap_n=0):
    return con(cid, {
        "content_width": "boxed",
        "boxed_width": box(1280),
        "flex_direction": "column",
        "flex_align_items": "center",
        "flex_gap": gap(gap_n),
        "padding": pad(top, 22, bottom, 22),
    }, elements, inner=False)


def head_820(cid, elements, gap_n=18, bottom=48):
    return con(cid, {
        "content_width": "boxed",
        "boxed_width": box(820),
        "flex_direction": "column",
        "flex_align_items": "center",
        "flex_gap": gap(gap_n),
        "padding": pad(0, 0, bottom, 0),
        "width": {"unit": "%", "size": 100, "sizes": []},
    }, elements)


LEADER_PHOTO_CSS = """selector {
  width: 168px !important;
  height: 168px !important;
  max-width: 168px;
  margin: 0 auto 20px;
  background: #f3f4f6;
  border: 1px solid #e2e6ee;
  border-radius: 50%;
  overflow: hidden;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
}
selector img {
  width: 168px !important;
  height: 168px !important;
  max-width: none;
  object-fit: contain !important;
  padding: 14px;
  box-sizing: border-box;
  border-radius: 0 !important;
}"""

LEADER_SOCIAL_CSS = """selector .elementor-social-icon {
  width: 40px !important;
  height: 40px !important;
  background: #f3f4f6 !important;
  color: #20293a !important;
  border: 1px solid #e2e6ee !important;
  border-radius: 50% !important;
  display: inline-flex !important;
  align-items: center;
  justify-content: center;
}
selector .elementor-social-icon svg {
  width: 17px;
  height: 17px;
  fill: currentColor;
}
selector .elementor-social-icon i {
  font-size: 17px;
}
selector .elementor-social-icon:hover,
selector .elementor-social-icon:focus {
  background: #3A5BCC !important;
  color: #fff !important;
  border-color: #3A5BCC !important;
}"""

CLIENT_CAROUSEL_CSS = """selector {
  position: relative;
  overflow: visible;
}
selector .elementor-image-carousel-wrapper.swiper {
  width: calc(100% - 124px) !important;
  max-width: none !important;
  margin: 0 62px !important;
  padding: 0 !important;
  overflow: hidden !important;
}
selector .elementor-swiper-button {
  position: absolute !important;
  top: 50% !important;
  transform: translateY(-50%) !important;
  inset: auto !important;
  width: 44px !important;
  height: 44px !important;
  margin: 0 !important;
  flex-shrink: 0;
  border: 1px solid #d1d5dc;
  border-radius: 50%;
  background: #fff;
  color: #414a57;
  display: flex !important;
  align-items: center;
  justify-content: center;
  box-shadow: none;
  z-index: 2;
}
selector .elementor-swiper-button-prev { left: 0 !important; right: auto !important; }
selector .elementor-swiper-button-next { right: 0 !important; left: auto !important; }
selector .elementor-swiper-button svg {
  width: 18px;
  height: 18px;
  fill: currentColor;
}
selector .elementor-swiper-button:hover,
selector .elementor-swiper-button:focus {
  background: #3A5BCC;
  color: #fff;
  border-color: #3A5BCC;
}
selector .swiper-slide {
  background: #fff;
  border: 1px solid #e6e9ef;
  border-radius: 12px;
  min-height: 100px;
  height: auto !important;
  padding: 18px;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
}
selector .swiper-slide figure {
  margin: 0;
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}
selector .swiper-slide-image {
  max-height: 80px !important;
  width: auto !important;
  max-width: 100%;
  height: auto !important;
  object-fit: contain;
  border-radius: 0 !important;
}
@media (max-width: 767px) {
  selector .elementor-swiper-button {
    width: 36px !important;
    height: 36px !important;
  }
  selector .elementor-image-carousel-wrapper { gap: 10px; }
}"""


def leader_photo(hid, src, alt):
    return widget(hid, "image", {
        "image": {"url": src, "id": "", "alt": alt, "source": "url", "size": ""},
        "image_size": "full",
        "align": "center",
        "width": {"unit": "px", "size": 168, "sizes": []},
        "height": {"unit": "px", "size": 168, "sizes": []},
        "object-fit": "contain",
        "_margin": pad(0, 0, 0, 0),
        "custom_css": LEADER_PHOTO_CSS,
    })


def leader_social(hid):
    return widget(hid, "social-icons", {
        "social_icon_list": [
            {
                "social_icon": {"value": "fab fa-x-twitter", "library": "fa-brands"},
                "link": {"url": "#", "is_external": "", "nofollow": ""},
                "_id": uid(hid, "x"),
            }
        ],
        "shape": "circle",
        "align": "center",
        "icon_color": "custom",
        "icon_primary_color": "#f3f4f6",
        "icon_secondary_color": "#20293a",
        "hover_primary_color": "#3A5BCC",
        "hover_secondary_color": "#FFFFFF",
        "icon_size": {"unit": "px", "size": 17, "sizes": []},
        "icon_padding": {"unit": "px", "size": 11, "sizes": []},
        "image_border_border": "solid",
        "image_border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
        "image_border_color": "#e2e6ee",
        "_margin": pad(0, 0, 0, 0),
        "custom_css": LEADER_SOCIAL_CSS,
    })


def leader_card(key, src, alt, name, role, bio):
    name_s = {
        "title": name,
        "header_size": "h5",
        "align": "center",
        "title_color": "#000000",
        "_margin": pad(0, 0, 4, 0),
        "custom_css": "selector .elementor-heading-title { margin: 0; }",
    }
    name_s.update(typo("Montserrat", 24, 32, "700"))
    return con(uid(key, "card"), {
        "content_width": "full",
        "flex_direction": "column",
        "flex_align_items": "center",
        "flex_gap": gap(0),
        "padding": pad0(),
        "width": {"unit": "px", "size": 396, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
        "flex_grow": 0,
        "flex_shrink": 0,
    }, [
        leader_photo(uid(key, "photo"), src, alt),
        widget(uid(key, "name"), "heading", name_s),
        body_center(uid(key, "role"), f"<p>{role}</p>", 15, 26, "#55606f", "600", mb=14),
        body_center(uid(key, "bio"), f"<p>{bio}</p>", 15, 26, "#55606f", mb=14),
        leader_social(uid(key, "social")),
    ])


def about_leaders_section():
    return section_box("3e12020", 80, 80, [
        head_820("52cc40f", [
            h2_center("bd8e7db", "Meet Our Leaders"),
            body_center(
                "4f6a638",
                "<p>The driving force behind Emrose E-World&rsquo;s success and innovation.</p>",
            ),
        ], 18, 48),
        con("ffb32aa", {
            "content_width": "boxed",
            "boxed_width": box(820),
            "flex_direction": "row",
            "flex_justify_content": "center",
            "flex_align_items": "flex-start",
            "flex_gap": gap(28),
            "flex_wrap": "wrap",
            "padding": pad0(),
            "width": {"unit": "%", "size": 100, "sizes": []},
        }, [
            leader_card(
                "anthony",
                IMG + "Emrose-E-World-Logo-Final-scaled-e1772373098355-600x600.png",
                "Emrose E-World",
                "Anthony E",
                "Proprietor of Emrose E-World",
                "Leads Emrose E-World with a focus on precision engineering and project delivery.",
            ),
            leader_card(
                "rubini",
                IMG + "Arighni-Logo-Final-600x450.png",
                "Arighni E-World",
                "Rubini L",
                "Proprietrix of Arighni E-World",
                "Simplifies compliance and empowers business growth with confidence.",
            ),
        ]),
    ])


def about_values_section():
    return section_box("e184v01", 56, 56, [
        head_820("e184v02", [
            h2_center("e184v03", "Our Core Values"),
            body_center(
                "e184v04",
                "<p>At Emrose E-World, we prioritize precision in every detail, uphold integrity and transparency, and are dedicated to client satisfaction through continuous technological advancement.</p>",
            ),
        ], 18, 48),
    ])


CLIENT_FILES = [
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


def about_clients_section():
    gallery = [{"id": "", "url": IMG + name} for name in CLIENT_FILES]
    carousel = widget("e184c03", "image-carousel", {
        "carousel": gallery,
        "thumbnail_size": "full",
        "slides_to_show": "5",
        "slides_to_show_tablet": "3",
        "slides_to_show_mobile": "1",
        "slides_to_scroll": "1",
        "navigation": "arrows",
        "arrows_position": "outside",
        "arrows_size": {"unit": "px", "size": 18, "sizes": []},
        "arrows_color": "#414a57",
        "autoplay": "no",
        "infinite": "yes",
        "speed": 400,
        "image_stretch": "no",
        "image_spacing": "custom",
        "image_spacing_custom": {"unit": "px", "size": 24, "sizes": []},
        "link_to": "none",
        "gallery_vertical_align": "center",
        "custom_css": CLIENT_CAROUSEL_CSS,
    })
    return section_box("e184601", 80, 80, [
        head_820("e184c01", [
            body_center(
                "0badfbd",
                "<p>Trusted by Industry Leaders</p>",
                14,
                20,
                "#3A5BCC",
                "700",
                0.08,
                "uppercase",
            ),
            h2_center("3a9fa08", "Our Valued Clients"),
        ], 14, 48),
        con("e184c02", {
            "content_width": "full",
            "flex_direction": "column",
            "padding": pad(0, 22, 0, 22),
            "width": {"unit": "%", "size": 100, "sizes": []},
        }, [carousel]),
    ])


def _section_has_title(section, title):
    stack = [section]
    while stack:
        n = stack.pop()
        if isinstance(n, list):
            stack.extend(n)
            continue
        if not isinstance(n, dict):
            continue
        if n.get("widgetType") == "heading" and n.get("settings", {}).get("title") == title:
            return True
        stack.extend(n.get("elements") or [])
    return False


def patch_about_leaders(data):
    data = copy.deepcopy(data)
    content = data.get("content") or []
    replacements = {
        "Meet Our Leaders": about_leaders_section(),
        "Our Core Values": about_values_section(),
        "Our Valued Clients": about_clients_section(),
    }
    for i, sec in enumerate(content):
        for title, neu in replacements.items():
            if _section_has_title(sec, title):
                content[i] = neu
                break
    data["content"] = content
    return data


def patch_home(data):
    data = copy.deepcopy(data)
    hero = data["content"][0]
    s = hero["settings"]
    s["background_background"] = "slideshow"
    s["background_slideshow_gallery"] = [
        {"url": IMG + "Data-Centre-Plant_1200px-3d60931e.jpeg", "id": ""},
        {"url": IMG + "tenweb_media_sqmphmykd.webp", "id": ""},
    ]
    s["background_slideshow_loop"] = "yes"
    s["background_slideshow_slide_duration"] = 5000
    s["background_slideshow_slide_transition"] = "fade"
    s["background_slideshow_ken_burns"] = "yes"
    s["background_slideshow_ken_burns_zoom_direction"] = "in"
    s["background_slideshow_background_size"] = "cover"
    s["background_slideshow_background_position"] = "center center"
    delay = 0
    inner = hero["elements"][0]["elements"]
    for w in inner:
        if w.get("widgetType") in ("heading", "text-editor", "button"):
            w.setdefault("settings", {})
            w["settings"]["_animation"] = "fadeInUp"
            w["settings"]["_animation_delay"] = delay
            delay += 150
    return data


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    header = build_header()
    (OUT / "header.json").write_text(json.dumps(header, indent=2), encoding="utf-8")
    print("header", (OUT / "header.json").stat().st_size)

    footer = json.loads((SRC / "Footer.json").read_text(encoding="utf-8"))
    footer = rewrite_urls(patch_footer(footer))
    (OUT / "footer.json").write_text(json.dumps(footer, indent=2), encoding="utf-8")
    print("footer", (OUT / "footer.json").stat().st_size)

    manifest = {"header": "header.json", "footer": "footer.json", "pages": []}
    for fname, slug in PAGES:
        data = json.loads((SRC / fname).read_text(encoding="utf-8"))
        data = rewrite_urls(replace_html(data))
        if slug == "home":
            data = patch_home(data)
        if slug == "about-us":
            data = patch_about_leaders(data)
        dumped = json.dumps(data)
        if '"widgetType": "html"' in dumped:
            print("WARN html remains in", fname)
        out_name = f"{slug}.json"
        (OUT / out_name).write_text(json.dumps(data), encoding="utf-8")
        manifest["pages"].append({"slug": slug, "file": out_name, "title": data.get("title", slug)})
        print(slug, (OUT / out_name).stat().st_size)
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print("done")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "about-leaders":
        path = OUT / "about-us.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data = patch_about_leaders(data)
        path.write_text(json.dumps(data), encoding="utf-8")
        print("patched about leaders", path.stat().st_size)
    else:
        main()
