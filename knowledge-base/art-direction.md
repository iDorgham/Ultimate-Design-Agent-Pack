---
title: Art Direction Framework
summary: Develop distinct visual directions grounded in a brief and evidence.
---

# Art Direction Framework

Start with the audience, purpose, touchpoints, constraints, language, and existing assets. Identify what the design must communicate and what action or feeling it should support. Treat references as evidence of observable decisions, not templates to reproduce. Record creator, source, access date, whether the visual was inspected, and usage rights where relevant.

For significant creative work, develop at least two directions that differ in their central idea and composition. For each record:

| Dimension | Decision to make |
|---|---|
| Idea and audience | What is the concept and why might it suit this audience? |
| Composition | What leads the eye? How do scale, rhythm, density and alignment support the message? |
| Typography | What character, hierarchy, script coverage, licensing and fallback are needed? |
| Color and contrast | What roles do colors play? Which actual pairings need measurement? |
| Imagery and material | What subject, crop, illustration, texture or production process expresses the idea? Are rights clear? |
| Motion and interaction | What does motion communicate? What happens when motion is reduced or unavailable? |
| Cultural and production context | Which local meanings, languages, formats, physical processes or accessibility needs require validation? |
| Tradeoffs | Where might this direction fail, cost more, or be difficult to reproduce? |

Use these dimensions as choices rather than mandatory ingredients. Ask for a decision when it affects substantial production, unless the user has authorized autonomous execution. Use small reversible sketches or prototypes where useful. Keep the selected concept and rationale in the project record; do not present hypothetical sketches as delivered assets.

## Craft review

- **Typography:** Test hierarchy with real copy, long names and required scripts. Examine spacing, line breaks, weight and small-size legibility in the actual medium; record font licenses and fallback behavior.
- **Composition and imagery:** Check the focal point at intended sizes, balance detail with quiet space, and verify that crops preserve meaning. Use licensed or supplied assets and document any production restrictions.
- **Interaction and motion:** Make controls and states understandable without relying on motion or color alone. Check the intended screen sizes, keyboard paths and reduced-motion behavior when an interactive implementation exists.
- **Production:** Check vector joins, counters and one-color reproduction for marks; responsive variants and actual content for interfaces; dimensions, safe areas and readable captions for campaign assets. Record physical proofs or device checks that have not occurred.

Critique concrete artifacts against the brief. Name the location, observable effect and proposed change, then retest after revision. Separate taste preferences from barriers or production failures; a score alone does not establish quality.

The following exercises adapt the [November 29 secondary analyses](video-references.md#november-29-analysis-notes). Choose the exercise that addresses the open design decision.

### Compare directions

- For a type decision, set the same headline, price and body copy in each candidate pairing side by side. Hold the layout constant so differences in fit and emphasis are visible. Once a direction is selected, temporary preview controls can help tune type size or image crop against the real composition. Save the chosen values in the design system. [Type pairing board](../research/videos/DdePLUrzTA4.md) · [Live adjustments](../research/videos/7FU98O0JLHs.md)
- Before adding motion, capture the static layout. Give a fresh reviewer the brief, target reference and screenshot, and ask them to mark where the implementation diverges. Recheck those locations after revision. [Cook analysis](../research/videos/-bv2xKQzZio.md)
- Shrink the layout to a thumbnail and ask what draws the eye first, what the eye follows, and where it stops. If decoration draws attention away from the intended action, adjust its scale or the space around the action. Repeat for each supported reading direction. [Composition analysis](../research/videos/GEOmxbCs-c8.md)

### Test a mark's meaning

Show the mark briefly at its intended size, hide it, then ask a viewer to pick it out of a lineup of sector peers. Ask what the shape suggests before explaining the concept. Record mistaken identifications separately from unexpected associations. A mark can be easy to recognize and still communicate the wrong idea. [Recognition exercise](../research/videos/Ad0hBv_VMO0.md) · [Competitor comparison and ambiguous symbols](../research/videos/FtC38UkSVkA.md)

### Check color and motion in context

- When a token pairing fails contrast in use, record its foreground, background and role alongside the tested replacement in the shared palette. Check the replacement on each surface where the token is used. [Palette refinement analysis](../research/videos/Bu4hShtK7o8.md)
- For generated artwork, save the seed with the generator settings so another designer can recreate the approved variation. Confine animated detail to sections where it helps explain the subject. Compare prices or read dense copy with the effect running, then test the static version on mobile and with reduced motion enabled. [Generative art and motion analysis](../research/videos/85Avki4ihNE.md)

## Example: neighborhood bakery ordering page

Brief: help nearby customers order fresh bread for pickup; the bakery has documentary photography and a small mobile audience. These are illustrative directions, not researched user findings.

- **Market ledger:** A typographic menu, strong left alignment, restrained ink colors and numbered pickup steps evoke a working bakery. Its advantage is fast scanning; its risk is that a dense list may obscure photography and needs careful mobile spacing.
- **Morning table:** Large cropped documentary images, warmer color and an irregular editorial grid emphasize the daily ritual. Its advantage is sensory appeal; its risk is slower scanning and heavier image loading. Preserve a prominent text-based order action and test image loading.

Both directions use real menu content, legible controls and measured contrast. Test the core order journey before choosing visual detail; do not assume either direction is preferable without evidence and stakeholder context.
