---
title: Anti-Slop Ban List
summary: Concrete visual and interaction failure patterns to reject during design review.
applies-to:
  - Hermes Agent
  - Claude Code
  - Cursor
---

# Anti-Slop Ban List

Use this list as a critique aid, not a formula that forces every project into the same aesthetic. Every decision should be justified by audience, content, references and product constraints.

## Patterns to Question

The examples below are diagnostic prompts, not universal prohibitions: a pattern may be appropriate when it serves the brief. Accessibility and functional problems require investigation on their own merits. Evaluate the actual context and evidence before recommending a change.

- ❌ **What:** Beige or cream default backgrounds without a brand rationale. **Why it reads as AI slop:** It substitutes a fashionable palette for an actual identity. **✅ Do instead:** Derive surfaces from brand context, content needs and contrast testing.
- ❌ **What:** Purple-to-blue gradients as a default hero treatment. **Why it reads as AI slop:** It is an overused shortcut that communicates no specific product value. **✅ Do instead:** Use a distinctive composition, material, illustration or restrained brand color.
- ❌ **What:** Inter as the only typeface considered. **Why it reads as AI slop:** It skips typographic research and makes unrelated brands look alike. **✅ Do instead:** Evaluate a licensed, readable type family against the brand voice and language coverage.
- ❌ **What:** Three identical feature cards in a row by default. **Why it reads as AI slop:** Repeated boxes flatten information hierarchy. **✅ Do instead:** Choose a layout that reflects priority, relationship and content length.
- ❌ **What:** Emoji used as interface icons. **Why it reads as AI slop:** Rendering varies by platform and lacks a consistent visual system. **✅ Do instead:** Use a coherent icon set or purpose-designed SVG with accessible labels.
- ❌ **What:** Unstyled `rounded-lg shadow-lg` defaults. **Why it reads as AI slop:** Generic radius and shadow tokens reveal template-driven styling. **✅ Do instead:** Define a deliberate elevation and radius scale tied to component hierarchy.
- ❌ **What:** Lorem ipsum left in deliverables. **Why it reads as AI slop:** It conceals real content length, tone and interface behavior. **✅ Do instead:** Write representative, approved copy or label clearly marked sample content.
- ❌ **What:** Centered-everything layouts. **Why it reads as AI slop:** Alignment becomes repetitive and often weakens scan paths. **✅ Do instead:** Select alignment based on reading direction, content structure and responsive behavior.
- ❌ **What:** Stock “diverse team high-fiving” imagery as generic proof. **Why it reads as AI slop:** It feels staged and tells viewers nothing about this product. **✅ Do instead:** Show authentic work, product evidence or a purposeful commissioned visual.
- ❌ **What:** Gaussian-blur blobs as the only visual idea. **Why it reads as AI slop:** Decorative haze is disconnected from the brand and can reduce legibility. **✅ Do instead:** Use a meaningful graphic motif and preserve text contrast.
- ❌ **What:** A hero whose headline, action and artwork have no focal hierarchy. **Why it reads as AI slop:** Everything competes equally for attention. **✅ Do instead:** Make the primary message, proof and next action clearly legible in order.
- ❌ **What:** Desktop-only composition squeezed onto mobile. **Why it reads as AI slop:** It treats responsive design as an afterthought. **✅ Do instead:** Recompose around mobile reading order, touch targets and content priorities.
- ❌ **What:** Low-contrast text used for a fashionable muted aesthetic. **Why it reads as AI slop:** Style is prioritized over readable access. **✅ Do instead:** Validate text contrast against WCAG AA for the relevant text size.
- ❌ **What:** Arbitrary animation on every element. **Why it reads as AI slop:** Motion becomes noise and can impede users. **✅ Do instead:** Animate only to clarify state or spatial relationships; honor reduced motion.
- ❌ **What:** Fake buttons, links or controls that have no functional behavior. **Why it reads as AI slop:** A visual mockup is presented as a functioning product. **✅ Do instead:** Implement the interaction or explicitly label it as a static concept.
- ❌ **What:** Inconsistent spacing, radius and control heights between related components. **Why it reads as AI slop:** The interface lacks a maintained system. **✅ Do instead:** Define tokens and verify actual rendered components against them.

## Caution List

- **Caution:** Dark mode is not a simple color inversion. Recheck elevation, focus, contrast and imagery separately.
- **Caution:** Trend-led visual effects may date quickly. Tie them to an explicit audience or product rationale.
- **Caution:** Dense dashboards need hierarchy, not merely more cards. Test scanning and task completion with realistic data.
- **Caution:** Glass effects can obscure content. Ensure adequate contrast and a solid fallback surface.
- **Caution:** Algorithmic art can produce unpredictable results. Bound the system with stable parameters, brand rules and a static fallback.
- **Caution:** A library's default components are starting points. Verify focus states, keyboard paths and responsive layouts in the actual product.
- **Caution:** Reference copying can infringe IP or flatten originality. Extract principles and create an independent composition.
