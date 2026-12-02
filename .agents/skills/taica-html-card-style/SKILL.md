[SKILL.md](https://github.com/user-attachments/files/35733574/SKILL.md)
---
name: taica-html-card-style
description: Create or edit this project's single-page HTML teaching cards from notes using the established high-contrast modular style, responsive layout, and A4 portrait print design.
metadata:
  short-description: TAICA teaching card HTML style
---

# TAICA 教學圖卡 HTML 風格

Use this skill when creating or editing a teaching-card HTML file in this project, usually from a Markdown source in `notes/`. It defines the project's chosen visual system; do not offer alternate styles unless the user asks.

## Content and outputs

- Keep the card in Traditional Chinese for general readers. Focus on one concept and a few useful points; preserve the source note's meaning and do not invent facts or sources.
- Save the standalone HTML under `html/` with the same filename stem as its source note.
- Keep the HTML responsive for phone and desktop screens, and provide an A4 portrait print layout. The corresponding PNG is a separate output under `png/` when requested or when the project workflow calls for it; target 2480 × 3508 px (about 300 dpi).
- Use semantic HTML and keep important diagram meaning available to assistive technology. Prefer native text and CSS shapes for diagrams; use JavaScript only when interaction or drawing materially clarifies the concept.
- Do not add decorative illustrations. Do not depend on remotely hosted fonts, images, scripts, or stylesheets for the card to render.

## Visual system

Use a bold, high-contrast modular editorial layout. Keep the information hierarchy obvious and the geometry crisp: large heavy sans-serif Chinese title, compact section labels, strong rectangular divisions, square-corner panels, and thick dark rules. Use generous spacing so the card remains legible at A4 size.

Use these project colors as the starting palette:

| Role | Color | Use |
| --- | --- | --- |
| Paper | `#F7F5EE` | Main card background |
| Ink | `#181818` | Primary text, outlines, and rules |
| Muted | `#514E48` | Supporting text |
| Accent | `#EA572E` | Key terms, numbers, arrows, and emphasis |
| Accent soft | `#FFE0D3` | Small supporting highlight areas |
| Warning | `#F7CB50` | Small secondary highlight on dark blocks |
| Panel | `#FFFEFA` | Information cells and chart nodes |

Typical composition:

1. A small subject label with an orange dot.
2. A large, strong headline followed by a short explanatory lead.
3. A dark, rectangular core-concept block with a compact contrasting label.
4. A CSS/HTML diagram or flow chart that makes the main relationship visible.
5. A few numbered explanation modules in a clearly bounded grid.
6. A prominent takeaway or practical checklist, then concise sources at the foot of the card when available.

Treat this composition as a useful pattern, not a requirement to force every section into every topic. Choose diagram forms that explain the note's actual concept.

## Responsive and print behavior

- On desktop, keep the A4 portrait card centered with a readable maximum width.
- On narrow screens, scale the type and padding; stack chart steps and content modules into one column without horizontal scrolling.
- In print CSS, use A4 portrait (`210mm × 297mm`), hide page controls, and keep all card text and source links within the page. Preserve the palette with print color adjustment where supported.
- Avoid shrinking text to fit. If the content does not fit legibly on one page, shorten it with the user or split the content into another card.

## Reference

Use [`../../../html/風格提案/index.html`](../../../html/風格提案/index.html) to compare the original three proposals and refer to its second, “強對比模組式”, option for concrete examples of palette, panels, CSS flow chart, and responsive behavior.
