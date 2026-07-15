---
title: Skyline Weather
date: 2025-03
tags: React, TypeScript, Vite, API design
summary: A fast, offline-friendly weather dashboard with severe-weather alerts and a clean, glanceable layout.
draft: false
---

# Skyline Weather

Skyline is a progressive web app that turns raw forecast data into a calm, glanceable dashboard. It was built to answer one question quickly: *do I need a jacket in the next three hours?*

## Why I built it

Most weather apps bury the useful signal under ads and clutter. I wanted something that loaded instantly, worked offline after the first visit, and surfaced only what matters for the next 12 hours.

## Features

- Hourly and 7-day forecasts with an accessible, colorblind-safe temperature scale
- Severe-weather push alerts backed by a small service worker
- Offline caching so the last-known forecast is always available
- Saved locations that sync via an encrypted local store
- Keyboard-navigable and screen-reader tested

## Tech notes

The frontend is React + TypeScript on Vite. Forecast data is normalized through a thin adapter layer so I can swap providers without touching the UI. The service worker uses a stale-while-revalidate strategy to keep the app snappy while staying fresh.

```ts
async function getForecast(lat: number, lon: number) {
  const cached = await cache.match(key(lat, lon));
  const live = fetchForecast(lat, lon).then(update);
  return cached ?? live;
}
```

## What I learned

Building for offline-first forced me to think about state as something that *degrades gracefully* rather than something that is either present or absent.
