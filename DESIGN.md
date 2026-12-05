---
name: Orenth
description: Plain-English stock and crypto calls on a black, flat, fast page.
colors:
  paper: "#000000"
  surface: "#0b0b0b"
  sunken: "#161616"
  accent-wash: "#1b1b1b"
  ink: "#f2f2f2"
  ink-2: "#a8a8a8"
  ink-3: "#8c8c8c"
  hairline: "#1d1d1d"
  rule: "#2e2e2e"
  line-strong: "#6b6b6b"
  accent: "#ffffff"
  accent-btn: "#ededed"
  accent-ink: "#000000"
  gain: "#1cc294"
  loss: "#ff6161"
  hold: "#ffb259"
  gain-wash: "#061d16"
  loss-wash: "#260f0f"
  hold-wash: "#261b0d"
typography:
  display:
    fontFamily: "Geist, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
    fontSize: "clamp(40px, 6vw, 64px)"
    fontWeight: 500
    lineHeight: 1.02
    letterSpacing: "-0.04em"
  headline:
    fontFamily: "Geist, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
    fontSize: "32px"
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: "-0.035em"
  title:
    fontFamily: "Geist, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
    fontSize: "21px"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.025em"
  lead:
    fontFamily: "Geist, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
    fontSize: "21px"
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: "-0.02em"
  body:
    fontFamily: "Geist, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.6
  figure:
    fontFamily: "'Geist Mono', ui-monospace, 'SF Mono', 'Cascadia Mono', Consolas, monospace"
    fontSize: "21px"
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: "-0.02em"
    fontFeature: "'tnum' 1"
  label:
    fontFamily: "'Geist Mono', ui-monospace, 'SF Mono', 'Cascadia Mono', Consolas, monospace"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: "0.06em"
rounded:
  sm: "12px"
  md: "16px"
  pill: "999px"
spacing:
  s1: "8px"
  s2: "16px"
  s3: "24px"
  s4: "32px"
  s5: "48px"
  s6: "64px"
components:
  button-primary:
    backgroundColor: "{colors.accent-btn}"
    textColor: "{colors.accent-ink}"
    rounded: "{rounded.pill}"
    padding: "0 22px"
    height: "46px"
  button-primary-hover:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.accent-ink}"
  button-quiet:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0 22px"
    height: "46px"
  button-quiet-hover:
    backgroundColor: "{colors.sunken}"
  button-small:
    rounded: "{rounded.pill}"
    padding: "0 14px"
    height: "36px"
  card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.s3}"
  field:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: "0 14px"
    height: "46px"
  chip-buy:
    backgroundColor: "{colors.gain-wash}"
    textColor: "{colors.gain}"
    rounded: "{rounded.pill}"
    padding: "3px 9px"
  chip-short:
    backgroundColor: "{colors.loss-wash}"
    textColor: "{colors.loss}"
    rounded: "{rounded.pill}"
    padding: "3px 9px"
  chip-wait:
    backgroundColor: "{colors.hold-wash}"
    textColor: "{colors.hold}"
    rounded: "{rounded.pill}"
    padding: "3px 9px"
  chip-mute:
    backgroundColor: "{colors.sunken}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.pill}"
    padding: "3px 9px"
  nav-link-current:
    backgroundColor: "{colors.accent-wash}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "7px 14px"
---

# Design System: Orenth

## Overview

**Creative North Star: "The Black Ledger"**

Orenth is a black page with white and grey words on it. The look follows spline.design's colours: a pure black ground, near-black cards on thin grey lines, white for what to read first and two greys for what can wait. There is no light mode, no 3D and no decoration that costs load time. It stays flat and fast.

Colour is kept for meaning. Green, red and amber only ever say something about money or a call. Everything else is black, white and grey, so when colour shows up the reader knows it matters.

Words are set in Geist and figures in Geist Mono with tabular digits, so columns of prices line up. The page leads with a plain sentence, not a label.

**Key Characteristics:**
- Black ground (#000), cards a few greys up, edges drawn with hairlines, never shadows.
- White pill for the main action, outline pill for the second one.
- One drawn arrow for every "go there" link, stepping 3px on hover.
- Signal colours carry meaning only.
- Mono for figures and small capital labels; sans for everything else.
- Every control is at least 44px tall on a touch screen.

## Colors

A black-and-grey ground with three signal colours that are never used for decoration.

### Primary
- **Plain White** (accent, accent-btn): the primary button is a near-white pill (#ededed) that goes full white on hover, with a black label. Links are white too. White is the only accent.

### Neutral
- **Pure Black** (paper): the page ground, the inside of fields, the tab bar.
- **Card Black** (surface): cards, boxes and menus.
- **Well Grey** (sunken): the inside of a card: a hovered row, the words a "?" opens, a meter's track, a hovered quiet button. Lighter than the card, since nothing is darker than the page.
- **Selected Grey** (accent-wash): the current nav item and the demo banner.
- **Ink** (ink): headings, figures, anything read first.
- **Second Ink** (ink-2): body prose, nav links, secondary words.
- **Third Ink** (ink-3): labels, captions, meta, placeholders.
- **Hairline** (hairline): rules inside a card (table rows, label/value pairs).
- **Rule** (rule): card edges, section rules, table heads.
- **Control Edge** (line-strong): edges of fields, outline buttons and notices, and a whole-card link on hover.

### Signal
- **Gain Green** (gain): BUY, a gain, a target reached, a call that turned out right.
- **Loss Red** (loss): SHORT, a loss, a crossed stop, and an AVOID that points to a fall. Outside money it marks only a failure (a step that failed) and an action that cannot be undone.
- **Wait Amber** (hold): WAIT, and nothing else. A note to read first is grey; something that needs you is a white outline chip.
- Each has a dark wash (gain-wash, loss-wash, hold-wash) used behind the call box and chips of that colour.

### Named Rules
**The Meaning-Only Rule.** Green, red and amber say something about money or a call. Never use them for a brand moment, an icon or emphasis.

**The Neutral Side Rule.** The side of a trade (Long or Short) is a grey muted chip. A direction is not money, so it gets no colour.

**The No-Light-Mode Rule.** The page is black on every screen. Only print swaps to white paper and dark ink, with the signal colours darkened to read there.

## Typography

**Display Font:** Geist (with -apple-system, Segoe UI, Helvetica, Arial)
**Body Font:** Geist
**Label/Mono Font:** Geist Mono (with ui-monospace, SF Mono, Cascadia Mono, Consolas)

**Character:** One clean grotesque for words and its own mono for numbers. Headings are tight and slightly negative-tracked; labels are small, mono and in capitals.

The size scale is a 1.25 ratio: 13, 15, 17, 21, 26, 32, 40px.

### Hierarchy
- **Display** (500, 40px to 64px, 1.02): the one large line on the front page. A stressed word goes heavier (700), not coloured.
- **Headline** (600, 32px, 1.15): page titles. A ticker symbol on the analysis page sits at 40px, 600.
- **Title** (600, 21px, 1.2): section headings.
- **Lead** (500, 21px, 1.35): the line a box opens with. It speaks first.
- **Body** (400, 15px, 1.6): prose in ink-2, held to 68ch.
- **Figure** (Geist Mono 500, 21px in figure cells, 15px in tables, tabular-nums): every number in a table or figure cell.
- **Label** (Geist Mono 500, 12px, 0.04 to 0.06em, uppercase, ink-3): table heads, box titles, the dateline under a page title.

### Named Rules
**The Figure Rule.** Numbers in tables and figure cells are Geist Mono with tabular digits. A price inside a running sentence stays in Geist, with tabular-nums only.

**The Lead-First Rule.** No label sits above a lead or a page title. A box title in the label style may sit over plain content (a table, a list, figures), never over a lead.

## Layout

The shell is 1180px wide with 24px side padding. Spacing runs on an 8px base (8, 16, 24, 32, 48, 64). Cards stack 24px apart; sections sit 48px apart. Prose is held to 68ch, page intros to 62ch.

Grids use fixed splits (5/7, 1/1, 7/5) on wide screens and collapse to one column below 760px. Below 760px, a table of rows to act on turns each row into a small card, with each figure under its column's name. Figure rows auto-fit at 140px minimum.

On a phone (under 760px, or under 1000px in the installed app) a five-tab bar sits at the bottom and replaces the top menu. It hides while the keyboard is up. The top bar is 60px and sticky.

## Elevation & Depth

Flat. Depth comes from grey steps (black page, card black, well grey) and 1px lines, not shadows. The only shadows are on the two menu panels that float over the page (`0 18px 40px rgba(0,0,0,.7)`, and the same upwards from the tab bar), plus the search suggestion list.

### Named Rules
**The Hairline Lift Rule.** A card lifts by a grey step and a 1px rule, never by a shadow. Shadows are only for panels that float over content.

## Shapes

Three radii: 12px for fields, notes and small boxes; 16px for cards, the call box and menus; a full pill for buttons, chips, nav items and meters. Borders are always 1px. The only dashed edge is the screenshot drop zone.

## Components

### Buttons
- **Shape:** full pill (999px), 46px tall, 0 22px padding, Geist 500 at 15px.
- **Primary:** near-white fill with a black label; full white on hover.
- **Quiet:** transparent with a control-edge outline and white label; the well grey fill and a third-ink edge on hover.
- **Small:** 36px tall, 13px label; 44px tall on touch screens.
- **Hover:** colour changes over 180ms.

### Chips
- **Style:** small pill, 13px Geist 500, 1px edge in its own colour on its own wash.
- **Variants:** green for BUY or a gain, red for SHORT or a crossed stop, amber for WAIT, grey for anything without a money meaning (including trade side, tags and a call that was right by luck), a white outline for something that needs you (a step to see to, a broken rule), and an outline-only red for an AVOID that points to a fall.

### Cards / Containers
- **Corner Style:** 16px.
- **Background:** card black.
- **Shadow Strategy:** none (see Elevation & Depth).
- **Border:** 1px rule. A card that is one whole link fades its border to the control edge on hover (180ms ease-out).
- **Internal Padding:** 24px; a card that opens with a table has none and pads its cells instead.

### The Call
The box each analysis exists to deliver. The word (BUY, SHORT, WAIT, AVOID) is 32px Geist 600 in its signal colour, on that colour's wash with a 1px edge in the same colour. A plain AVOID is grey; an AVOID that points to a fall takes the red edge and word.

### Inputs / Fields
- **Style:** 46px tall, 12px radius, black fill, control-edge outline, 17px text.
- **Hover:** edge goes to third ink. **Focus:** a 2px white ring, 2px out.
- Figure fields type in Geist Mono with a sans placeholder.

### Navigation
- **Top bar:** sticky, black, hairline under it. Links are pills in second ink; hover gets the well grey, the current page the selected grey and white text.
- **Tab bar (phone):** five equal tabs, 24px icons over 13px labels, 56px tall. The current tab is white with a short 2px bar above its icon.
- **Footer:** small links in second ink above a rule, 44px tall each on touch.

### The Arrow
One drawn arrow (a 16px SVG used as a mask, so it takes the colour of its text). It closes each feature row on the front page and follows "go" links. On hover it moves 3px right over 180ms ease-out.

### Help Ring
A small 18px "?" ring beside a label or figure. It opens a short note in the well grey, in place. On touch the ring stays small but its hit area is 44px.

## Do's and Don'ts

### Do:
- **Do** keep the page black (#000) with cards on a 1px rule.
- **Do** use the white pill for the one main action and the outline pill for the rest.
- **Do** set every figure in a table or figure cell in Geist Mono with tabular digits.
- **Do** keep a price inside a sentence in Geist with tabular-nums.
- **Do** use the one drawn arrow for every "go there" link, stepping 3px on hover.
- **Do** make every tappable thing at least 44px tall on touch screens.
- **Do** time hover changes at 180ms ease-out.
- **Do** keep to one idea for motion: things arrive from the left, the way time runs on the charts. The call wipes in once (box, then its word rising out of a blur, then its sentence; under 750ms), charts draw in left to right as they come into view and the newest point beats once, meters and lean bars fill from where they start. Ease out with cubic-bezier(.16, 1, .3, 1); drawing in, which is seen as it comes up the screen, with cubic-bezier(.33, 1, .68, 1). Nothing is hidden ahead of time: a chart or bar starts drawing only on the first screen before it is shown, or just before it comes up from below, so saved copies and full-page screenshots show everything; and no clip or blur is left behind. A page that reloads itself (a scan under way) gets no draw-in.
- **Do** open menus and "?" sentences from where they were opened (200ms), close them at once, and cross-fade between pages with the top bar and tab bar holding still.
- **Do** make every action land: the "you are here" pill (top bar) and mark (tab bar) slide to the new place as the page changes; a button or tab icon gives fast (70ms) and settles back (240ms) (a button to 97%, a tab icon to 86%); a folded section opens and closes over 350ms when its title is pressed (never when the browser opens it for a find or a link); "Saved" boxes wipe in and their check draws itself; a link's arrow goes round once on hover and settles a step on; a right answer in practice is green with a drawn check, and a tally this answer changed turns over to its new number.
- **Do** switch movement off under reduced motion: the call only fades in, and the loading bars only light in turn, slower.

### Don't:
- **Don't** add a light mode, 3D or gradients.
- **Don't** use green, red or amber for anything that is not a call or money.
- **Don't** colour the side of a trade; Long and Short are grey chips.
- **Don't** put a label above a lead or a page title.
- **Don't** lift a card with a shadow.
- **Don't** draw a second arrow style or use a text glyph for an arrow.
- **Don't** animate a section just because it scrolled into view, count numbers up from zero (only a count you just changed turns over, by one), bounce, or loop anything that is not the loading screen.
