---
author: "Sebastien Rousseau"
title: "Privacy Policy: Zero Telemetry & Zero Cookies | NucleusFlow"
description: "Privacy policy for nucleusflow.com and the NucleusFlow crate: no cookies, no analytics beacons, no telemetry, and a strict Content Security Policy."
keywords: "nucleusflow privacy policy, zero telemetry ssg, no cookies documentation, gdpr compliant static site"
date: "2026-10-31T00:00:00+00:00"
updated: "2026-10-31T00:00:00+00:00"
apple_status_bar_style: "black-translucent"
apple-touch-icon: "https://cloudcdn.pro/nucleusflow/v1/icons/192x192.png"
banner: "https://cloudcdn.pro/nucleusflow/v1/logos/nucleusflow.svg"
canonical: "https://nucleusflow.com/privacy/"
Category: "Legal"
item_url: "https://nucleusflow.com/privacy/"
lang: "en-GB"
eyebrow: "Zero Telemetry"
headline: "Privacy Policy"
lead: "Zero tracking, zero analytics cookies, and 100% offline-capable software."
layout: "page"
locale: "en_GB"
logo: "https://cloudcdn.pro/nucleusflow/v1/logos/nucleusflow.svg"
manifest: "/manifest.json"
name: "NucleusFlow"
permalink: "https://nucleusflow.com/privacy/"
robots: "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"
rss: "/rss.xml"
short_name: "nucleusflow"
subtitle: "Zero tracking, zero analytics cookies, and 100% offline-capable software."
theme_color: "#11355c"
twitter_card: "summary_large_image"
url: "https://nucleusflow.com/privacy/"
viewport: "width=device-width, initial-scale=1, shrink-to-fit=no"
author_url: "https://sebastienrousseau.com/"
copyright_year: "2026"
licence_note: "Dual-licensed under Apache-2.0 or MIT."
tagline: "Fast, flexible, and secure static site generator and content processing pipeline in Rust with zero unsafe code."
license_url: "https://opensource.org/licenses/Apache-2.0"
favicon_ico: "https://cloudcdn.pro/nucleusflow/v1/favicon.ico"
touch_icon: "https://cloudcdn.pro/nucleusflow/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
og_locale: "en_GB"
language: "en-GB"
---

## 1. Zero Telemetry in `nucleusflow` Library &amp; CLI

The `nucleusflow` Rust library crate and command-line binary operate 100% locally on your files. They contain **zero telemetry**, **zero crash-reporting beacons**, and **zero outbound network requests** during project scaffolding (`new`) or static site compilation (`build`).

---

## 2. Zero Tracking on `nucleusflow.com`

This documentation website (`https://nucleusflow.com`) is a purely static site compiled with `ssg` and served by Cloudflare (Workers static assets):

* **No Cookies**: We do not set tracking, advertising, or session cookies.
* **No Third-Party Analytics**: We do not embed Google Analytics, Meta pixels, or third-party behavioral scripts.
* **Local Theme Preference Only**: Your selected colour theme (`light`, `dark`, or `system`) is stored exclusively in your browser's local `localStorage` under the key `visage-theme-mode` and is never transmitted over the network.
* **Client-Side Search**: Site search queries run entirely in-browser against the static `/search-index.json` file.
* **Contact Form**: If you voluntarily submit a message via the [Contact](/contact/) page, the fields you enter (`name`, `email`, `message`) are processed via Formspree solely to deliver your inquiry to the maintainer.
