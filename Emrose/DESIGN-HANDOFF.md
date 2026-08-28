# 5c051879-ae95-4992-873e-9ba382cbcaf0 implementation handoff

This archive is the source of truth for turning the design into production code. Start from `index.html`, then preserve the visual system, responsive behavior, and interactions found in the exported files.

## Implementation target
- Build production UI from the exported design, not a loose reinterpretation.
- Preserve typography scale, spacing rhythm, color tokens, border radii, shadows, motion timing, and component states.
- Replace static placeholders only when the target app has real data or functional equivalents.
- Keep generated product UI free of Open Design chrome, preview labels, or design-process annotations.
- Treat this handoff as a visual contract: if implementation choices conflict, match the exported pixels and behavior first, then refactor internals.

## Source map
- Primary entry: `index.html`
- HTML screens detected: 15
- Stylesheets detected: 1
- Script/component files detected: 1
- Supporting assets detected: 118

## Responsive contract
Validate the implementation across this 2025–2026 viewport matrix:
- Mobile compact: 360×800
- Mobile standard: 390×844
- Mobile large: 430×932
- Foldable / small tablet: 600×960
- Tablet portrait: 820×1180
- Tablet landscape: 1024×768
- Laptop: 1366×768
- Desktop: 1440×900
- Wide desktop: 1920×1080

For responsive web exports, treat these as a modern breakpoint system for one adaptive web experience, not three fixed screenshots. Do not split responsive web into unrelated native app screens unless the project explicitly includes native targets. Use semantic layout thresholds, fluid `clamp()` type/spacing, and container queries where component width matters more than viewport width. Preserve any CSS media queries, container queries, fluid `clamp()` scales, and layout changes already present in the exported files.

## Design fidelity contract
- Extract reusable tokens before writing components: background, surface, foreground, muted text, border, accent, radius, shadow, spacing, type scale, and motion duration/easing.
- Map product screens, in-app modules/components, optional landing page, and optional OS widget surfaces before coding. Keep these surfaces separate in the target architecture.
- Match layout geometry: max-widths, gutters, grid columns, card proportions, sticky/fixed elements, and viewport-specific navigation.
- Preserve real copy, labels, and data shown in the export. Do not replace specific text with generic marketing filler.
- Preserve interactive affordances: hover, focus, pressed, disabled, loading, validation, copy/share, tab/accordion, modal/sheet, and keyboard states where present.
- Preserve accessibility semantics when converting: headings stay hierarchical, controls remain buttons/links/inputs, focus states stay visible.
- Do not keep prototype-only annotations, frame labels, or Open Design chrome in the production UI.

## CJX-ready UX contract
- Use `DESIGN-MANIFEST.json` as the machine-readable map for screens, app modules, OS widgets, landing pages, tokens, interactions, and viewport checks.
- Screen-file-first: when multiple user-facing surfaces exist, implement each HTML screen as its own route/file. Treat `index.html` as a launcher/overview when the manifest marks it that way, not as a combined final UI.
- If `landing.html`, app screens, platform screens, or OS widget files exist, preserve those boundaries in the target app instead of merging them into one page.
- A single self-contained `index.html` is acceptable only when the export truly contains one user-facing screen and its CSS/JS are structured enough to extract tokens, components, states, and behavior.
- If separate `css/` or `js/` files exist, treat them as source of truth for token/component/interactions before porting to React, Vue, SwiftUI, Compose, or another target stack.
- In-app modules/components are product UI blocks inside the app. OS widgets are home-screen/lock-screen/quick-access surfaces outside the app. Do not merge those concepts.

## Color and brand contract
- Use the exported design tokens and product/domain context as the color source of truth.
- Do not introduce warm beige / cream / peach / pink / orange-brown background washes unless they are already explicit brand/reference colors in the export.
- A stylesheet or design/token file was detected; inspect it for canonical color variables before choosing framework theme tokens.

## Implementation sequence for AI coding tools
1. Open `index.html` and `DESIGN-MANIFEST.json`; identify every screen file, launcher/overview file, app module, and interaction before coding.
2. If multiple HTML screens exist, map them to separate routes/surfaces first; do not merge `landing.html`, product app screens, platform screens, or OS widgets into one route.
3. Extract a token table from CSS/root styles and inline styles before building framework components.
4. Build product screens and domain-specific in-app modules from largest layout regions down to controls; avoid starting with isolated atoms that lose spatial intent.
5. Port responsive behavior across the modern viewport matrix and test each semantic breakpoint before cleanup.
6. Port interactions and states, then replace static placeholders only with real app data or functional equivalents.
7. Keep optional landing page and OS widget surfaces as separate surfaces if present.
8. Compare final screenshots against the export at 360×800, 390×844, 430×932, 820×1180, 1024×768, 1366×768, 1440×900, and 1920×1080 before declaring done.

## Entry points
- `about-us.html`
- `career-corner.html`
- `cart.html`
- `contact.html`
- `index.html`
- `privacy-policy.html`
- `product/east-facing-residential-plan.html`
- `product/first-floor-residential-plan.html`
- `product/north-facing-residential-plan.html`
- `product/south-facing-residential-plan.html`
- `product/west-facing-residential-plan.html`
- `projects.html`
- `services.html`
- `shop.html`
- `terms-and-conditions.html`

## Styles
- `assets/css/site.css`

## Scripts/components
- `assets/js/site.js`

## Assets and supporting files
- `assets/img/arch.webp`
- `assets/img/Arighni-Logo-Final-1024x768.png`
- `assets/img/Arighni-Logo-Final-1536x1152.png`
- `assets/img/Arighni-Logo-Final-2048x1536.png`
- `assets/img/Arighni-Logo-Final-300x225.png`
- `assets/img/Arighni-Logo-Final-600x450.png`
- `assets/img/Arighni-Logo-Final-768x576.png`
- `assets/img/Arighni-Logo-Final-scaled.png`
- `assets/img/Data-Centre-Plant_1200px-3d60931e.jpeg`
- `assets/img/ductwork-info.webp`
- `assets/img/East-Facing-100x100.png`
- `assets/img/East-Facing-150x150.png`
- `assets/img/East-Facing-300x300.png`
- `assets/img/East-Facing.png`
- `assets/img/ElectricalELV-scaled-1.jpeg`
- `assets/img/Emrose-E-World-Logo-Final-scaled-e1772373098355-100x100.png`
- `assets/img/Emrose-E-World-Logo-Final-scaled-e1772373098355-1024x1024.png`
- `assets/img/Emrose-E-World-Logo-Final-scaled-e1772373098355-150x150.png`
- `assets/img/Emrose-E-World-Logo-Final-scaled-e1772373098355-300x300.png`
- `assets/img/Emrose-E-World-Logo-Final-scaled-e1772373098355-600x600.png`
- `assets/img/Emrose-E-World-Logo-Final-scaled-e1772373098355-768x768.png`
- `assets/img/Emrose-E-World-Logo-Final-scaled-e1772373098355.png`
- `assets/img/First-Floor-100x100.png`
- `assets/img/First-Floor-150x150.png`
- `assets/img/First-Floor-300x300.png`
- `assets/img/First-Floor.png`
- `assets/img/Gemini_Generated_Image_8979pb8979pb8979-scaled.png`
- `assets/img/header-pipes-valve-zone-and-fire-alarm-control-system-at-industrial-plants-300x200.webp`
- `assets/img/header-pipes-valve-zone-and-fire-alarm-control-system-at-industrial-plants-600x400.webp`
- `assets/img/header-pipes-valve-zone-and-fire-alarm-control-system-at-industrial-plants.webp`
- `assets/img/image_1.webp`
- `assets/img/image_3.webp`
- `assets/img/image_of_client-removebg-preview.png`
- `assets/img/North-Facing-100x100.png`
- `assets/img/North-Facing-150x150.png`
- `assets/img/North-Facing-300x300.png`
- `assets/img/North-Facing.png`
- `assets/img/Picture1-1.jpg`
- `assets/img/Picture1.png`
- `assets/img/Picture10.jpg`
- `assets/img/Picture10.png`
- `assets/img/Picture11.jpg`
- `assets/img/Picture12.jpg`
- `assets/img/Picture13.jpg`
- `assets/img/Picture14.jpg`
- `assets/img/Picture15.jpg`
- `assets/img/Picture16.jpg`
- `assets/img/Picture17.jpg`
- `assets/img/Picture18.jpg`
- `assets/img/Picture19.jpg`
- `assets/img/Picture2.jpg`
- `assets/img/Picture21.jpg`
- `assets/img/Picture22.jpg`
- `assets/img/Picture23-1-300x169.jpg`
- `assets/img/Picture23-1-600x338.jpg`
- `assets/img/Picture23-1.jpg`
- `assets/img/Picture25-300x169.jpg`
- `assets/img/Picture25-600x338.jpg`
- `assets/img/Picture25.jpg`
- `assets/img/Picture26-1.png`
- `assets/img/Picture27.png`
- `assets/img/Picture28.png`
- `assets/img/Picture29.png`
- `assets/img/Picture3.jpg`
- `assets/img/Picture3.png`
- `assets/img/Picture4.jpg`
- `assets/img/Picture4.png`
- `assets/img/Picture5-2.jpg`
- `assets/img/Picture5.jpg`
- `assets/img/Picture6-1.jpg`
- `assets/img/Picture6-2.jpg`
- `assets/img/Picture7-1.jpg`
- `assets/img/Picture7.png`
- `assets/img/Picture8-2.jpg`
- `assets/img/Picture8.jpg`
- `assets/img/Picture9-2.jpg`
- `assets/img/Picture9.jpg`
- `assets/img/Screenshot-2026-03-24-184218.png`
- `assets/img/Screenshot-2026-03-24-184322.png`
- `assets/img/South-Facing-100x100.png`
- `assets/img/South-Facing-150x150.png`
- `assets/img/South-Facing-300x300.png`
- `assets/img/South-Facing.png`
- `assets/img/tenweb_media_s4xsaxzzt.webp`
- `assets/img/tenweb_media_sb2ktkzf0.webp`
- `assets/img/tenweb_media_scmzpk2ch.webp`
- `assets/img/tenweb_media_sferamlzc.webp`
- `assets/img/tenweb_media_sfvxy5l1r.webp`
- `assets/img/tenweb_media_shqegtl7n.webp`
- `assets/img/tenweb_media_sixh7yo9n.webp`
- `assets/img/tenweb_media_skbawbrlz.webp`
- `assets/img/tenweb_media_SKBJDDHR9.webp`
- `assets/img/tenweb_media_skziyclvr.webp`
- `assets/img/tenweb_media_sn8aedulg.webp`
- `assets/img/tenweb_media_sqjncxl9c.webp`
- `assets/img/tenweb_media_sqmphmykd.webp`
- `assets/img/tenweb_media_suviwwpz0.webp`
- `assets/img/tenweb_media_suymzd6mm.webp`
- `assets/img/tenweb_media_swei89wdj.webp`
- `assets/img/tenweb_media_syqsrazs4.webp`
- `assets/img/tenweb_media_szmxzoscm.webp`
- `assets/img/Upload-1.jpg`
- `assets/img/Ventilation-Systems-1536x864.jpg-1024x576.webp`
- `assets/img/Ventilation-Systems-1536x864.jpg-300x169.webp`
- `assets/img/Ventilation-Systems-1536x864.jpg-600x338.webp`
- `assets/img/Ventilation-Systems-1536x864.jpg-768x432.webp`
- `assets/img/Ventilation-Systems-1536x864.jpg.webp`
- `assets/img/West-Facing-100x100.png`
- `assets/img/West-Facing-150x150.png`
- `assets/img/West-Facing-300x300.png`
- `assets/img/West-Facing.png`
- `assets/img/Why-BIM-and-VDC-Are-Essential-for-Subcontractors-in-Large-Scale-MEP-Projects-1170x646.jpg-1024x565.webp`
- `assets/img/Why-BIM-and-VDC-Are-Essential-for-Subcontractors-in-Large-Scale-MEP-Projects-1170x646.jpg-300x166.webp`
- `assets/img/Why-BIM-and-VDC-Are-Essential-for-Subcontractors-in-Large-Scale-MEP-Projects-1170x646.jpg-600x331.webp`
- `assets/img/Why-BIM-and-VDC-Are-Essential-for-Subcontractors-in-Large-Scale-MEP-Projects-1170x646.jpg-768x424.webp`
- `assets/img/Why-BIM-and-VDC-Are-Essential-for-Subcontractors-in-Large-Scale-MEP-Projects-1170x646.jpg.webp`
- `emrose-e-world.zip`
- `image.png`

## Coding checklist for AI tools
1. Inspect `index.html` and `DESIGN-MANIFEST.json` first and identify reusable components before coding.
2. Implement each user-facing screen file as its own route/surface; keep launcher, landing, app, platform, and OS widget files separate.
3. Extract design tokens into the target stack: colors, type scale, spacing, radius, shadows, and motion.
4. Implement layout with real 2025–2026 responsive breakpoints, fluid type/spacing, and container-query-aware component behavior; test with no horizontal overflow.
5. Preserve interactive controls, hover/focus/pressed states, form behavior, validation, and copy actions where present.
6. Implement domain-specific in-app modules with real states; do not flatten them into generic cards.
7. Keep landing page, product screens, and OS widget/quick-access surfaces separate when present.
8. Confirm the production result visually matches the exported design before refactoring internals.
9. Reject implementation shortcuts that flatten the design into generic cards, generic gradients, placeholder stats, or framework-default typography.
10. If a detail is ambiguous, keep the exported HTML/CSS/JS behavior rather than inventing a new pattern.
