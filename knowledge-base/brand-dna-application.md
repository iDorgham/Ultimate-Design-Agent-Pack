---
title: Applying an Approved Brand DNA
summary: Reuse governed brand decisions across creative work without flattening channel differences.
---

# Apply the Brand DNA

Before producing brand, logo, interface, motion, social, campaign, or marketing work, look for the project's `brand-dna.json` and `brand-dna.md`. Read the JSON for semantic tokens and machine-readable rules; use the Markdown record for evidence, rationale, exceptions, and approval context. Reuse supplied context rather than asking for it again.

## Trust and status

- Apply rules with status `approved` from a record whose brand status is `approved`.
- Treat `observed`, `inferred`, and `candidate` items as evidence or proposals. Do not present them as canonical rules; label any use as a working assumption and request owner approval when it changes a consequential design decision.
- Confirm the record matches the brand and note its `recordVersion` in the brief or handoff. Never merge two brands' tokens because both records are present.
- If the record is absent, stale, incomplete, or conflicts with the user's current direction, state what is missing and continue with clearly labeled assumptions when useful. Ask only for a decision that blocks responsible work.

## Apply, adapt, and hand off

- Map semantic tokens to the actual output: color roles, typography, spacing, shape, imagery, voice, logo use, and relevant interaction or motion rules. Preserve token names in implementation notes instead of inventing near-duplicate values.
- Follow channel rules and documented exceptions. Consistency means recognizable shared principles, not identical layouts or the same crop on every platform.
- For new proposals, show how they relate to existing principles and flag any intentional departure for review. Do not silently change the canonical DNA.
- Carry the DNA version, token mapping, exceptions, sources, approval status, and unresolved checks into the project record or creative handoff. Do not claim schema validation, contrast testing, legal review, or owner approval unless performed.
- Keep private source files and raw analytics out of generated output. Reference source IDs and approved derived findings only.
