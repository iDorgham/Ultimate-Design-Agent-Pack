Starting video analysis...
Full analysis result saved to: D:\Work\AI\Projects\Hermes Design Pack\video_7eCK9ioNpqU_analysis_20261129_110418.md
Note: This tool performs AI-based visual and audio analysis, not verbatim transcription. For detailed speech transcription, use `manus-speech-to-text` instead.
Analysis result:

This analysis examines the "AI design workflow 2026" tutorial as a primary source for a modern design toolkit.

### Creator and Title
*   **Creator:** The speaker is identified by his on-screen chat interface as "Jordan."
*   **Title:** "AI design workflow 2026."

### AI Design Workflow Steps

1.  **Product Research & Strategy (ChatGPT):**
    *   Define the core behavior and target audience.
    *   Prioritize features for a Minimum Viable Product (MVP).
    *   Map the user flow.
    *   **Decision Rule:** Rank features by expected frequency of use; cut anything that doesn't serve the "main job" (e.g., finding a show and buying a ticket).

2.  **Visual References (Mobbin):**
    *   Search design galleries by screen type (e.g., "seat map," "checkout") to analyze existing patterns.
    *   Observe specific decisions: card clutter, price display, and scarcity indicators.

3.  **Design Exploration (Figma):**
    *   Use **Figma Make** to spin up multiple visual variations (typography, color, layout) side-by-side.
    *   Establish a design system of reusable components (event cards, buttons, seat icons).
    *   **Quality Check:** Use the "2-second test"—can a user identify the lineup within two seconds?

4.  **Functional Build (Claude Code):**
    *   Convert Figma designs into a working version using HTML, CSS, and JS.
    *   **Method:** Provide the AI with requirements, visual direction, and references.
    *   **Quality Check:** Fill the UI with realistic sample data (long artist names, different ticket tiers) to identify edge cases like text clipping or layout crowding.

5.  **Presentation (Gamma 5):**
    *   Transform the project into a case study deck using an AI agent.
    *   **Method:** Edit the AI-generated outline to ensure narrative flow before generating visuals.
    *   Apply custom theme presets or import existing decks as style references.

### Tools and Integration
*   **Figma Make:** AI-assisted design variations.
*   **Claude Code:** Terminal-based AI coding assistant.
*   **Gamma 5:** AI presentation tool with connectors for Notion, Slack, and HubSpot.
*   **Mobbin:** UI/UX design research library.

### Evidence vs. Interpretation
*   **Evidence:** The creator demonstrates a "round-trip" workflow where design changes can be made in Figma and subsequently updated in the code via Claude.
*   **Interpretation:** The creator suggests this process makes work feel "more connected," implying a reduction in the friction traditionally found between design and development phases.

### Access and Installation
*   **Access:** Most tools (ChatGPT, Mobbin, Figma, Gamma) are web-based SaaS platforms.
*   **Claude Code:** Shown as a command-line interface. Installation details (e.g., via npm or brew) are not shown and should be verified via official Anthropic documentation.

### Recommended Workflow: The "Realistic Data Stress Test"
To identify UI failures before handoff, use an AI agent (like Claude) to generate a functional prototype and populate it with "extreme" realistic data (e.g., the longest possible string for a name, empty states, or maximum capacity views). This reveals "bloat" or "cramped" layouts that static mockups often miss.
