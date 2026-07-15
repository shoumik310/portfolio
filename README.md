# Portfolio

A dependency-free static portfolio website. Content is authored as Markdown files
with light frontmatter and dropped into `content/` folders. A small Python script
generates `content/manifest.json`, and the site renders entirely from that manifest
in the browser — no framework, no bundler, and no external network requests at runtime.

**Live site:** https://shoumik310.github.io/portfolio/

## How it works

```
content/projects/*.md        ┐
content/certifications/*.md   ├─▶  python3 tools/build.py  ─▶  content/manifest.json  ─▶  browser renders
content/experience/*.md       │
content/education/*.md        ┘
```

1. You write a Markdown file with frontmatter and drop it into the right folder.
2. `tools/build.py` scans the folders and regenerates `content/manifest.json`.
3. `index.html` + `js/main.js` fetch the manifest and render every section client-side.
4. On push to `main`, a GitHub Action rebuilds the manifest automatically.

Drafts (`draft: true`) are skipped. Missing frontmatter keys never crash the build
or the site. If no `summary` is given, one is derived from the first line of the body.

## Local preview

```bash
python3 tools/build.py            # regenerate content/manifest.json
python3 -m http.server            # serve the folder
# open http://localhost:8000
```

Open `http://localhost:8000` for the main page. Detail pages look like
`http://localhost:8000/item.html?type=projects&id=weather-app`.

## Add content — cookbook

Create a new `.md` file in the matching folder, then run `python3 tools/build.py`.
The `id` used in URLs is just the filename without `.md`.

> **Frontmatter gotchas**
>
> - `tags` must be a **single comma-separated line** (e.g. `tags: React, TypeScript, API design`).
>   YAML-style block lists (each item as `- item` on its own line) are **not** supported by the
>   minimal parser and will be ignored.
> - Dates (`date`, `start`, `end`) should be written as `YYYY-MM` (or `YYYY-MM-DD`) so entries
>   sort correctly. Use `Present` for an ongoing `end`.

### Add a project

`content/projects/my-project.md`

```markdown
---
title: My Project
date: 2025-06
tags: React, TypeScript, API design
link: https://your-live-site-url
repo: https://github.com/your-username/my-project
image: my-project.png
summary: One-sentence description (optional — falls back to first body line).
draft: false
---

# My Project

Multi-paragraph description in Markdown. Supports headings, **bold**, *italic*,
`inline code`, fenced code blocks, [links](https://your-link-here), images, and lists.
```

### Add a certification

`content/certifications/my-cert.md`

```markdown
---
title: My Certification
issuer: Certifying Body
date: 2025-03
credential_url: https://your-credential-url
image: my-cert.png
summary: What the certification validates (optional).
draft: false
---

Body describing what the certification covers.
```

### Add an experience entry

`content/experience/my-role.md`

```markdown
---
role: Software Engineer
company: Some Company
start: 2023-06
end: Present
location: Remote
summary: One-line description of the role (optional).
draft: false
---

- Highlight one
- Highlight two
- Highlight three
```

### Add an education entry

`content/education/my-degree.md`

```markdown
---
degree: B.S. in Computer Science
school: Some University
start: 2016-09
end: 2020-05
gpa: 3.8/4.0
summary: Concentration / focus (optional).
draft: false
---

## Coursework
- Course one
- Course two

## Honors & activities
- Something notable
```

## Images

Drop image files into `content/images/` and reference them by filename in the
`image:` frontmatter key (or with `![alt](filename.png)` in a body — relative
sources resolve against `content/images/`).

## Sorting

- Projects & certifications: by `date` descending.
- Experience & education: by `end` descending; `Present` / empty sorts newest.

## Site-wide settings

Edit `content/site.json` for your name, tagline, intro, contact links, and the
list of interest chips. No rebuild needed for `site.json` — it is read directly
by the browser.

## Automated builds

`.github/workflows/build.yml` runs on every push to `main` (and via manual
dispatch). It runs `tools/build.py` and commits `content/manifest.json` only if it
changed, using a `[skip ci]` message to avoid loops. You can commit the manifest
yourself too — the Action just keeps it honest.
