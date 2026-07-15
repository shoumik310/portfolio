---
title: This Portfolio Site
date: 2025-06
tags: HTML, CSS, JavaScript, Python, Static site
repo: https://github.com/shoumik310/portfolio
summary: A dependency-free static portfolio built around a markdown file-drop system and a tiny Python build step.
draft: false
---

# This Portfolio Site

The site you are reading is itself a project. It is built with vanilla HTML, CSS, and JavaScript — no framework, no bundler, no runtime network calls — plus a small stdlib-only Python build script.

## The idea

I wanted adding a project to feel like writing a note, not editing code. So content lives as markdown files with light frontmatter. Drop a file into `content/projects/`, run one command, and it appears on the site.

## How it works

- `tools/build.py` scans the content folders and writes a single `manifest.json`
- The browser fetches that manifest and renders every section client-side
- A small hand-written markdown renderer handles the article bodies
- A GitHub Action rebuilds the manifest automatically on each push

## Features

- Light/dark theme with no flash of the wrong theme on load
- Reveal-on-scroll animations that fully respect `prefers-reduced-motion`
- Deterministic gradient thumbnails derived from each item's id
- Accessible by design: skip links, focus-visible styles, real buttons, sane contrast
- XSS-safe rendering — frontmatter is injected as text, never HTML

## Why vanilla

Constraints breed clarity. Keeping the toolchain to "a browser and Python" made the whole thing easy to understand, easy to host anywhere, and fast for visitors.
