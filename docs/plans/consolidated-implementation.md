# Hermes Marketing Studio — consolidated implementation plan

**No. The full conversation is not yet implemented.** The repository contains the photo and video production commands, craft guides, character-pack builder, shot-document renderer, provider guidance, and the six-photo, two-Reel restaurant example. It also contains Brand DNA, project memory, and a social publishing workflow. The monthly planner, Arabic integration, script humanizer, social layout production, reusable question bank, and expanded agent handoffs are still proposed. The supplied YouTube workflows are only partly verified. [Current creative production workflow](../../workflows/creative-production.md) · [Current social workflow](../../workflows/social-media-automation.md) · [Previs evidence register](../../knowledge-base/previs-cases.md)

The most important improvement is to connect **the business objective, the creative decision, the production asset, and the result**. For a restaurant trying to fill weekday tables, Hermes should be able to explain why a Tuesday Reel exists, which offer and audience it serves, what must be filmed, where the booking link goes, and what evidence would justify running it again.

## 1. Add a marketing brief that governs the campaign

Keep `/design-studio` as the conversational front door. Add `/content-studio` for monthly marketing work. Both use the same project record and support natural language.

- **Create a campaign brief.** Record the business objective, audience, customer insight, offer, approved claims and evidence, desired action, conversion destination, dates, channels, budget, and production capacity. Distinguish organic, paid, and personal work. Keep campaign decisions separate from permanent Brand DNA.

- **Define success before creating content.** Agree on a primary KPI, its definition, data source, reporting period, and baseline or target when supplied. For weekday bookings, use completed bookings when available. If only link clicks are measurable, report clicks and identify the measurement gap.

- **Assign each placement a job.** A chef Reel can build interest, a carousel can answer a menu question, and a Story can send viewers to a booking page. Record the audience, message, proof, CTA, and destination where applicable. Use campaign and placement IDs to connect approved tracking links and later results.

- **Plan within capacity.** Show estimated design work, shoot sessions, unique assets, language variants, and generation costs where available. If the proposed calendar exceeds the user’s budget or available talent, offer a smaller mix and show what it preserves.

## 2. Make monthly planning, artistic brainstorming, and bulk production work together

Support **Explore ideas**, **Plan a month**, and **Prepare for production**. “Plan my month” defaults to a complete dated calendar, placement briefs, creative preview, and workload. The user can develop the entire month or any selection into production files.

| Capability | Implementation commitment |

|---|---|

| **Bulk artistic brainstorming** | Expand `creative-direction` into monthly premises, recurring series, and individual executions. Ground open briefs in three distinct directions, each with a brand rationale, hero composition, character role, motion example, and production demand. Keep a reserve idea bank. |

| **Monthly and quantity planning** | Accept exact counts or propose a cadence for stills, video, designs, or a mix. Respect actual dates, timezone, partial weeks, offer windows, and capture availability. Count placements, slides, Story frames, unique media, adaptations, and language variants separately. |

| **Campaign preview** | Show a calendar overview and representative executions appropriate to the requested mix. A mixed campaign might show a feed design, carousel sequence, and scripted Reel. A design-only campaign gets representative layouts. Label sketches, written briefs, and rendered previews accurately. |

| **Social and brand design** | Expand `social-brand-kit` and add `social-layout-production` for announcements, offers, testimonials, educational carousels, Stories, covers, and end cards. Produce slide-level copy, composition, typography, crop, accessibility, and export guidance. Create editable artwork when suitable tools are available. |

| **Photos, videos, and 3D** | Retain `/photo-studio` and `/video-studio`. Connect every selected placement to its shot descriptions, references, prompts, video boards, edit and sound notes, or 3D scene instructions. Group capture work by location, talent, and setup while preserving publication order. |

| **Reusable people and places** | Keep approved real or fictional characters versioned, with labeled angles, contact sheet, individual views, usage notes, and a portable archive. Link character, wardrobe, product, location, and style references by ID. Record missing real-location angles before planning a move that exposes them. |

Extend the craft references as a **decision library**. Cover camera categories and representative models, lenses by shot and working distance, studio and natural lighting, posing and expression across body types, photographic effects, cinema support and movement, focus, coverage, grading, and transitions. Each entry should answer *when to choose it, how to set it up, how to describe the visible result, and what to check*. Maintain the Blender, Higgsfield, and Tein routes with source links, verified handoffs, and dated limitations. Use the supplied videos and additional creator cases only for steps that can be substantiated.

## 3. Integrate Arabic, script humanization, and conversational guidance

**Arabic.** Integrate MediaBubble’s Arabic runtime at a reviewed, pinned revision. Check its license, preserve attribution, and reuse a compatible project installation. Pass the approved brand voice, speaker, audience, market, register, terminology, and campaign facts into the skill. Maintain separate artwork copy, caption, CTA, dialogue, subtitles, and alt text. Review rendered Arabic layouts for shaping, RTL order, mixed-direction names and prices, wrapping, and phone readability. [Requested Arabic skill](https://github.com/mediabubble-adv/arabic-skill)

**Script humanization.** Add a dedicated Arabic and English editing skill. Give each recurring speaker a voice profile. Preserve claims, prices, pronunciation, and character continuity while rewriting for natural speech. Deliver clean recording copy, a performance version aligned with shot beats, and subtitle breaks. Label estimated duration separately from a timed recording.

**Natural conversation.** Apply one guide to the coordinator, brainstormer, and every user-facing specialist. Respond to a concrete detail from the brief, ask one useful question when a decision is missing, and end each substantive reply with what was completed and what happens next. Match the user’s language and energy. Support “you choose,” “skip this,” and “catch me up.”

**Prepared questions and memory.** Build the 12 topic packs already identified, from goals and Brand DNA through photography, Arabic, production constraints, and revisions. Use **about 70% reusable patterns and 30% original questions** as a library design target. Retrieve only the relevant patterns. Track the decision each question resolves, when to skip it, and where the answer belongs. Keep reusable guidance, workspace preferences, project snapshots, conversation recaps, and source evidence separate. A correction to one Reel stays local unless its intended scope is broader.

## 4. Make commands, agents, and provider execution predictable

Keep `/content-studio` as the campaign command. Support `/brainstorm`, `/plan`, `/calendar`, `/preview`, `/workload`, `/select`, `/briefs`, `/designs`, `/scripts`, `/humanize`, `/storyboards`, `/prompts`, `/review`, `/revise`, `/export`, `/results`, `/status`, and `/help`. Group help by task and show common recipes first.

| User says | Hermes does |

|---|---|

| “Plan December and show me whether we can shoot it in one afternoon.” | `/plan /preview /workload` |

| “Design next week’s approved Arabic carousels.” | `/select week 2, approved, Arabic, carousels /designs` |

| “Make Mira’s dialogue sound natural, then board her Reels.” | `/select Mira, reels /scripts /humanize /storyboards` |

| “The offer price changed. Show me everything affected.” | `/revise` identifies linked captions, artboards, voiceovers, subtitles, and approvals requiring review. |

| “Which series should we repeat next month?” | `/results` compares available outcomes against campaign objectives, identifies missing evidence, and proposes the next experiment. |

Operations run left to right. Filters intersect and display the matched count. Empty selections produce no edits. Stable IDs connect **campaign → idea → placement → localized design or media deliverable → shot → reference → result**. Existing standalone photo/video inputs continue to render.

One coordinator owns the calendar and merges updates. Use a marketing strategist, art director, social designer, Arabic editor, script editor, photo/video planner, continuity reviewer, and performance analyst as bounded roles. Parallelize independent placements when authorized. Keep copy approval, layout fitting, and rendered review in sequence. Specialists receive selected IDs and relevant decisions, and return artifacts plus proposed memory changes.

Keep GPT and Claude planning portable through documented Markdown and JSON handoffs. Use dedicated Higgsfield and Magnific guidance for supported MCP operations, plus dated comparison profiles for other tools. Keep preparation, generation, export, scheduling, and publication explicit. For a generation run, retain selected settings, estimate where available, job ID, output, and retry status. Live paid generation remains an outstanding integration check.

## 5. Close the loop and prove the system works

**Delivery order**

1. **Campaign foundation.** Implement the marketing brief, monthly planner, stable IDs, scoped commands, question library, memory updates, and backward-compatible export to the production renderer.

2. **Creative production.** Add bulk ideation, social layout production, Arabic integration, script humanization, campaign previews, and role-specific handoffs. Complete the source audit for the craft and previs guides.

3. **Marketing operations.** Connect asset review, approval status, publishing handoff, and results import. Accept manual CSV results as the baseline and use authorized connectors where available. Preserve metric definitions, reporting windows, and missing data. Feed supported findings into the next brief as hypotheses.

4. **Packaging and verification.** Register skills, commands, examples, and dependencies in the installer. Verify both single-agent and delegated workflows, Arabic present and absent, and a host with no generation or design connector.

**Flagship acceptance case:** A Cairo restaurant wants more weekday bookings. Plan **8 single-image posts, 4 three-slide carousels, 4 Reels, and 8 three-frame Story sequences**. Reconcile **24 placements, 44 still-image uses, and 4 finished videos**, with localized artboards and unique assets reported separately. The chef is available for one afternoon. The terrace becomes unavailable. An approved offer price changes. Hermes must adapt the shoot, identify every affected placement and language variant, preserve unaffected approvals, and hand off only the revised work.

The campaign is complete when the marketer can answer four questions from the files: **Why are we making this? What exactly must be produced? What changed and who needs it? What did the available results teach us?**

**Done:** The current implementation has been checked against the conversation, and the remaining requirements are consolidated here. **Next implementation milestone:** Deliver the campaign brief, monthly calendar, question library, and one end-to-end restaurant planning run before extending the production integrations.

## Continuation checkpoint — 30 November 2026

The first foundation milestone is implemented locally: [Content Studio](../../commands/content-studio.md), [Campaign Planning](../../skills/campaign-planning/SKILL.md), [monthly workflow](../../workflows/monthly-content-planning.md), [campaign brief](../../templates/campaign-brief.md), [12-topic question library](../../knowledge-base/campaign-question-bank.md), and [planner API/CLI](../reference/campaign-planner.md). The [fictional restaurant calendar](../examples/restaurant-december/01-calendar.csv) and workload reconcile 24 placements, 44 still-image uses, 4 distinct video uses, 8 unique still assets, and 4 unique video assets. English/Arabic bookkeeping requests 88 still-artboard uses; Arabic copy and artwork remain pending.

The helper validates authored data, filters selected placements, reports deduplicated workload and dependency impact, and exports to the unchanged standalone renderer. Offer-price and terrace changes are advisory impact reports; they do not automatically rewrite content or reset approval states. Existing merged Arabic setup is retained, with installer summary and multi-client dispatch regressions corrected. Source and prompt checks are separate from creative, rendering, client-discovery, and live-provider verification.

**Next milestone:** Dedicated social layout production and Arabic/English script humanization, followed by real rendered campaign previews and bounded production-role handoffs. Results CSV import, language-specific approval governance, actual constrained-shoot adaptation, live paid generation, and publication integrations remain open. See the [current project status](project-status.md) for final QA evidence and publishing decisions.
