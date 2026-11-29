---
title: UI Library Decision Tree
summary: A constraint-led shortlist for selecting frontend component libraries.
applies-to:
  - Hermes Agent
  - Claude Code
  - Cursor
---

# UI Library Decision Tree

Use this tree as a starting hypothesis, not a substitute for checking framework compatibility, accessibility, maintenance, licensing and current package size. “Tailwind + shadcn” combines styling primitives and copy-into-project components rather than a conventional hosted component package.

```text
What are you building?
├── Corporate or enterprise application
│   ├── Broad component coverage and consistent patterns → Ant Design
│   └── React application with highly customizable primitives → Mantine
├── Dense data dashboard
│   ├── Integrated charts/forms and rapid React delivery → Mantine
│   └── Data-grid-heavy operational UI → Ant Design
├── Marketing or conversion landing page
│   ├── Own the markup and styling; compose accessible primitives → Tailwind CSS + shadcn/ui
│   └── Vue project and utility-first styling → Tailwind CSS + Headless UI
├── Clean editorial or content-forward interface
│   ├── Minimal component footprint and typographic control → Coss
│   └── React primitives with flexible styling → Radix UI
├── Documentation site
│   ├── Next.js documentation framework → Nextra
│   └── Framework-neutral documentation → Docusaurus
└── Content management-backed editorial site
    └── React app with composable headless primitives → Radix UI
```

## Comparison

Bundle weight varies by framework, selected components, build setup and tree-shaking. Treat the labels below as relative implementation expectations, not measured package-size claims. Measure the production build before shipping.

| Library | Best for | Avoid when | Bundle weight | Theming |
|---|---|---|---|---|
| Ant Design | Enterprise React tools with comprehensive components | You need a tiny bespoke marketing page or non-React stack | Medium-to-large; measure selected imports | Strong tokens and theme configuration |
| Mantine | React dashboards and product interfaces | You need framework neutrality or minimum dependencies | Medium; verify modules and output | Extensive provider-based theming |
| Tailwind CSS + shadcn/ui | Custom-branded React interfaces assembled from source components | You require a precompiled, centrally upgraded component library | Variable; utility output and copied components | High control in source and design tokens |
| Radix UI | Accessible composable React primitives | You need a complete visual system without additional styling | Low-to-medium by chosen primitives | Styling is intentionally caller-controlled |
| Headless UI | Accessible unstyled patterns, particularly with Tailwind | You want a ready-made themed component suite | Low-to-medium by components | Caller supplies the visual system |
| Coss | Lightweight, clean React UI patterns | You depend on a large ecosystem or non-React support | Verify current build; expected compact scope | Inspect current API and theme approach |
| Nextra | Next.js documentation websites | You are building a general-purpose application or not using Next.js | Framework-dependent; evaluate site output | Theme and MDX customization |
| Docusaurus | Documentation portals and versioned technical content | You need a bespoke app shell or framework-agnostic site | Framework-dependent; measure generated site | Theme swizzling and CSS customization |

## Selection checklist

1. Identify framework, rendering mode, target devices and existing design tokens.
2. Write down the three most demanding component needs and accessibility requirements.
3. Check current maintenance, license, keyboard behavior and documented browser support.
4. Prototype one representative screen with the leading candidate; test bundle output and responsive behavior.
5. Record the chosen library, version, styling model and rejected alternatives so future contributors understand the trade-off.

For the representative screen in step 4, give each candidate the same task and realistic edge cases. On a ticket checkout, try a long event name, several price tiers and a sold-out performance at the narrowest supported width. Record whether the user can still identify the event, compare the available prices and find the next valid action. Use observed clipping or ambiguous states to decide which components need customization. Adapted from the [November 29 prototype analysis](../research/videos/7eCK9ioNpqU.md).
