---
name: "Mochila de Emergência — Warm Field Kit"
description: "Mobile-first emergency readiness design system with warm parchment surfaces, high-contrast amber-ochre actions, forest-pine valid states, and tabular monospace dates."
---

## Overview

**Mochila de Emergência** is a calm, dependable mobile-first inventory manager for household and personal 72-hour emergency kits. Rather than feeling like a sterile spreadsheet or an alarming red-alert dashboard, it uses a **Warm Field Kit** aesthetic: clean parchment-tinted surfaces, crisp `1px` tonal dividers, zero drop shadows, and generous breathing room so users can scan expiration dates and update supplies in seconds—even under stress.

- **Audience:** Individuals and families maintaining emergency backpacks, first-aid supplies, water, and non-perishable food.
- **Design Style:** Modern Frosted Glass & Field Imagery — translucent glassmorphic cards (`backdrop-blur-md` with 75–80% surface opacity) layered over warm editorial kit photography, crisp `1px` semi-transparent borders, product thumbnails, and tabular monospace dates for instant scannability.

## Colors

The palette pairs a warm, grounded **Ochre Amber** primary for key actions (`+ Novo Item`, `Salvar Alterações`) with a **Forest Pine** secondary for valid/ready status indicators (`Válido`), set against warm off-white surfaces. Destructive and expired states (`Vencido`, `Excluir`) use semantic crimson error tokens paired with explicit icons and labels.

```yaml
colors:
  light:
    primary: "#903F00"
    on-primary: "#FFFFFF"
    primary-container: "#B45309"
    on-primary-container: "#FFF1EB"
    secondary: "#39665E"
    on-secondary: "#FFFFFF"
    secondary-container: "#B9EADE"
    on-secondary-container: "#1F4E46"
    tertiary: "#005998"
    on-tertiary: "#FFFFFF"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#93000A"
    background: "#FFF8F6"
    on-background: "#231914"
    surface: "#FFF8F6"
    surface-dim: "#EAD6CD"
    surface-bright: "#FFF8F6"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#FFF1EB"
    surface-container: "#FEEAE1"
    surface-container-high: "#F8E4DB"
    surface-container-highest: "#F2DFD6"
    on-surface: "#231914"
    surface-variant: "#FADDCE"
    on-surface-variant: "#564338"
    outline: "#897267"
    outline-variant: "#DDC1B3"
    inverse-surface: "#3A2E28"
    inverse-on-surface: "#FFEDE5"
  dark:
    primary: "#FFB68E"
    on-primary: "#532200"
    primary-container: "#B45309"
    on-primary-container: "#FFF1EB"
    secondary: "#A0D0C5"
    on-secondary: "#013730"
    secondary-container: "#1F4E46"
    on-secondary-container: "#BCECE1"
    tertiary: "#9FCAFF"
    on-tertiary: "#003259"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000A"
    on-error-container: "#FFDAD6"
    background: "#1B110C"
    on-background: "#F2DFD6"
    surface: "#1B110C"
    surface-dim: "#1B110C"
    surface-bright: "#433731"
    surface-container-lowest: "#150C08"
    surface-container-low: "#231914"
    surface-container: "#281D18"
    surface-container-high: "#332822"
    surface-container-highest: "#3E322C"
    on-surface: "#F2DFD6"
    surface-variant: "#564338"
    on-surface-variant: "#DDC1B3"
    outline: "#A48C7F"
    outline-variant: "#564338"
    inverse-surface: "#F2DFD6"
    inverse-on-surface: "#3A2E28"
```

## Typography

**Plus Jakarta Sans** anchors headlines and card titles with geometric clarity. **Instrument Sans** handles body copy, form labels, and helper text with crisp legibility at small mobile sizes. **Source Code Pro** is reserved for expiration dates (`DD/MM/AAAA`) and quantity readouts (`Qtd: 1`) with `tabular-nums` alignment.

```yaml
typography:
  headline-lg:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
    letterSpacing: -0.5px
  headline-lg-mobile:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 26px
    fontWeight: 700
    lineHeight: 32px
    letterSpacing: -0.3px
  headline-md:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 28px
    letterSpacing: -0.2px
  title-lg:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: -0.1px
  title-md:
    fontFamily: "Plus Jakarta Sans"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Instrument Sans"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-md:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Instrument Sans"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.2px
  label-sm:
    fontFamily: "Instrument Sans"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 14px
    letterSpacing: 0.3px
  mono-md:
    fontFamily: "Source Code Pro"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0px
  mono-sm:
    fontFamily: "Source Code Pro"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0px
```

## Layout & Spacing

Mobile-first single-column **Fluid Grid** tailored to `390px` viewports, expanding cleanly up to a centered `480px` container on larger screens. An `8px` base rhythm (with `4px` micro-steps) governs padding and gaps: `20px` page margins and `16px` vertical rhythm between item cards.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 12px
  gutter-lg: 16px
  gutter-xl: 20px
  section: 24px
  page-margin: 20px
```

## Elevation & Depth

**Frosted Glass & Translucent Layering.** Components float over soft editorial background imagery using translucent surfaces (`bg-light-surface-container-lowest/75`, `bg-light-surface-container-low/70`) paired with `backdrop-blur-md` and crisp `1px` semi-transparent borders (`border-light-outline-variant/60`). This creates modern visual depth while preserving high-contrast legibility for every label and status badge.

## Shapes

Crisp utilitarian `12px` corners (`rounded-md`) on item cards, primary buttons, and form inputs, paired with `8px` (`rounded`) on secondary action buttons and `9999px` (`rounded-full`) on status badges (`Válido` / `Vencido`) and summary pills.

```yaml
rounded:
  sm: 6px
  DEFAULT: 8px
  md: 12px
  lg: 16px
  xl: 20px
  full: 9999px
```

## Motion & Micro-interaction

Interactions are immediate and tactile without decorative loops. Button presses, input focus rings, and card hover states respond within `120ms`.

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 200ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Tone of voice:** Calm, practical, and direct in Brazilian Portuguese (`pt-BR`). No alarmist jargon.
- **Capitalisation:** Sentence case for body copy and labels; Title Case for screen titles (`Itens da Mochila`, `Cadastrar Novo Item`) and primary buttons (`Salvar Alterações`, `+ Novo Item`).
- **Terminology:** Always use **Mochila**, **Item**, **Quantidade (`Qtd`)**, **Data validade**, **Válido**, and **Vencido** to match the backend schema.
- **Numbers & Dates:** Dates strictly follow `DD/MM/AAAA` in `Source Code Pro` with `tabular-nums`.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Badge** → `@components/badge.html` — `badge-numeric`, `badge-dot`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
