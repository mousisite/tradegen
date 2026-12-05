# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

The same site is wrapped as an iPhone app (Capacitor, `mobile/`) that loads orenth.app; the design language stays the website's.

## Users

Mostly beginners who arrive from TikTok on a phone, often signed out, looking at one stock or coin they heard about. They want to know whether to buy now, wait, or stay away, and how sure anyone can be. A smaller group signs in to keep a paper-trading journal, set alerts and run scans.

## Product Purpose

Orenth checks a stock or coin, tests that exact setup on years of its own past prices after trading costs, and says Buy, Wait or Avoid with how often the setup worked. It says plainly when there is no edge. Success is a visitor who understands one call, trusts how it was made, and comes back to check the next one.

## Positioning

Every call shows its own record: how many times the same setup came up on this instrument's past prices and how many times it worked, with the margin of error, beside a public track record of its past calls that is never edited. It tells people when not to buy.

## Operating Context

Phone first, one hand, often inside TikTok's in-app browser. Visitors look around a seeded example account before signing in. Signed-in use is a journal, a portfolio, alerts, a watchlist, routines and scans. Pages: front page, analyse, research, Find (scans), screener, portfolio, journal and its breakdown, monitor (alerts, watchlist, theses), strategies, strategy tests, popular stock pages, a public track record, Learn (price-action lessons and practice), calculators, pricing, account, settings, sign-in, legal.

## Capabilities and Constraints

- Flask and Jinja templates, one shared stylesheet (`static/style.css`) whose colours are CSS custom properties; charts are SVG drawn on the server with those same properties, so a token change reaches them.
- Black only: no light theme (decided 2026-12-04).
- No moving 3D or heavy animation; pages stay flat and fast on a phone (decided 2026-12-04).
- Selling is paused: everything is free, and no price or upgrade button may come back unless the owner says so.
- Calls are BUY, WAIT, AVOID and SHORT; gains, losses and holds are colour-coded and must stay readable at small sizes in tables of figures.
- Not financial advice, said on every page.

## Brand Commitments

- The name Orenth and its mark (`templates/_mark.html`).
- Visual reference chosen by the owner: spline.design, its look and its colours (black ground, white and grey type, pill buttons, quiet dark cards). Orenth takes the style, never Spline's name, logo, art or words.
- Plain, short sentences a beginner can follow; no jargon without a one-line explanation.

## Evidence on Hand

- Real calls, counts and outcomes from the public record (`/record`, `record.csv`) and the 48 popular stock pages.
- The seeded example account's analyses, journal and portfolio.
- No testimonials, user counts, press or awards exist; none may be invented.

## Product Principles

1. Show the record behind every call, never the call alone.
2. Say "no edge" as clearly as "buy".
3. A beginner on a phone understands the first screen without help.
4. Numbers stay legible: figures, tables and colours of gain and loss outrank decoration.
5. Nothing claimed that the site cannot show.

## Accessibility & Inclusion

Text and controls meet WCAG AA contrast (4.5:1 for body text) on every surface; visible keyboard focus; touch targets sized for one-handed phone use; works without JavaScript for reading.
