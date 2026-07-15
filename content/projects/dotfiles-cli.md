---
title: dotsync — a dotfiles CLI
date: 2024-11
tags: Go, CLI, DevEx, Cobra
summary: A single static binary that versions, links, and syncs your dotfiles across machines with zero runtime dependencies.
draft: false
---

# dotsync

`dotsync` is a small command-line tool for managing dotfiles across machines. It compiles to a single static binary — drop it on a fresh box and you are one command away from your full environment.

## The problem

Every new laptop meant an evening of copying configs, fixing symlinks, and remembering which machine had the "good" `.vimrc`. Existing managers were either too heavy or required a runtime I did not want to install first.

## Features

- `dotsync link` idempotently symlinks tracked files into place
- `dotsync push` / `pull` sync through any git remote
- Per-host overlays so work and personal machines can differ cleanly
- A dry-run mode that prints exactly what would change
- Zero dependencies — one binary, no interpreter required

## Usage

```bash
dotsync init ~/dotfiles
dotsync link --host laptop
dotsync push -m "add tmux config"
```

## Design

Built in Go with Cobra for the command tree. State lives in a single declarative manifest, so the tool is fully reproducible: given the same manifest and remote, any machine converges to the same layout.
