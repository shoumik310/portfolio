---
title: TrailMate
date: 2024-08
tags: React Native, Expo, Mobile, Maps
summary: A mobile companion for day hikers with offline maps, a trip-safety check-in, and a lightweight trail journal.
draft: false
---

# TrailMate

TrailMate is a mobile app for day hikers who wander into places without cell signal. It keeps the essentials — where you are, where the trail goes, and who knows you are out there — working entirely offline.

## Features

- Downloadable offline map tiles per region
- Breadcrumb tracking that draws your route as you go
- A "safety check-in" that shares an expected return time with a trusted contact
- A simple trail journal with photos and elevation notes
- Battery-conscious background location that sips, not gulps

## Building for offline

Phones lie about connectivity constantly, so every feature assumes the network is gone. Map tiles, routes, and journal entries all live in local storage and reconcile when signal returns.

## Stack

React Native with Expo for fast iteration across iOS and Android. Map rendering uses vector tiles cached on-device; the journal persists to a local database and syncs opportunistically.

## Status

A working prototype used on a handful of real hikes. Next up: elevation profiles and a shared-trip mode for groups.
