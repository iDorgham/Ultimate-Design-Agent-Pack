Starting video analysis...
Full analysis result saved to: D:\Work\AI\Projects\Hermes Design Pack\video__ZSrFN_ayZs_analysis_20261129_110558.md
Note: This tool performs AI-based visual and audio analysis, not verbatim transcription. For detailed speech transcription, use `manus-speech-to-text` instead.
Analysis result:

This report provides a detailed analysis of the design/branding tutorial video for an AI-enhanced portable multi-agent design toolkit.

### 1. Source Identification
*   **Creator/Channel:** NextLevelBuilder
*   **Topic:** "How to make AI apps not look like AI" using Claude Code and specific "Skills" plugins.

### 2. Tools, Repositories, and Installation Details
The toolkit consists of six primary AI "skills" (instruction sets) integrated via the **Claude Code** CLI.

**Packaged Installation Commands (Provisional):**
*   **Frontend Design (Anthropic):**
    *   `/plugin marketplace add anthropic/skills`
    *   `/plugin install example-skills@anthropic-agent-skills`
*   **UI UX Pro Max (NextLevelBuilder):**
    *   `npx ui-ux-pro-max-cli init --ai claude`
*   **Impeccable (pbakaus):**
    *   `npx impeccable install`
    *   `/impeccable init` (Saves product context)
*   **UI Skills / Baseline-UI (ibelick):**
    *   `npx skills add https://github.com/ibelick/ui-skills --skill baseline-ui`
*   **Web Design Guidelines (Vercel):**
    *   `npx skills add vercel-labs/agent-skills --skill web-design-guidelines`
*   **Webapp Testing (Anthropic):**
    *   (Included in the `anthropic/skills` package)

### 3. Step-by-Step Method and Decision Rules

**A. Establish the Design Plan (Frontend Design Skill)**
*   **Rule:** Generate a "Design Plan" before writing any code.
*   **Components:** A palette of 4-6 colors, specific typefaces for headlines vs. body text, and a layout concept.
*   **Quality Check:** Review the plan against the brief; if any element looks like a "generic default," the agent must change it before proceeding.

**B. Generate the Design System (UI UX Pro Max Skill)**
*   **Rule:** Search a library of 79 styles, 192 palettes, and 119 UX guidelines to create a custom system.
*   **Output:** A master file saved in the project to ensure all subsequent pages follow identical rules (consistency).

**C. Critique and Command-Driven Polish (Impeccable Skill)**
*   **Workflow:** Run a design audit first to receive a scored review (e.g., scoring pages out of 40).
*   **Actions:** Use targeted commands:
    *   `/impeccable bolder`: Makes safe designs braver.
    *   `/impeccable quieter`: Calms down "loud" or busy designs.
    *   `/impeccable typeset`: Fixes hierarchy and font scales.
    *   `/impeccable layout`: Adjusts spacing and "room to breathe."
    *   `/impeccable polish`: Final quality pass.

**D. Accessibility and Technical Audit (Web Design Guidelines Skill)**
*   **Rule:** Audit against 100+ rules (accessibility, focus states, screen reader support).
*   **Action:** Fix high-severity issues (e.g., hidden buttons on keyboard tab, incorrect tag usage for checkboxes).

**E. Visual Validation (Webapp Testing Skill)**
*   **Method:** The agent opens the app in a real browser (390px for mobile, 1440px for desktop) and takes screenshots.
*   **Decision Rule:** Fix any layout breaks or overlapping elements visible in the screenshots.

### 4. Caveats and Limitations
*   **Default Behavior:** Claude is noted to "play it safe" by default, leading to generic layouts (purple gradients, rounded cards, standard fonts).
*   **Prompt Specificity:** The "UI UX Pro Max" skill requires specific adjectives (e.g., "calm," "warm," "motivating") to avoid generic results.
*   **Processing Time:** The final stacked workflow takes longer because the agent must design, build, review, and test sequentially.

### 5. Recommended Master Workflow/Prompt
The video suggests a specific five-step stack for a single build to transform a generic app into a designer-grade product.

**The "Final Stack" Prompt Strategy:**
1.  **Define Product:** Name, target audience, and desired emotional feel.
2.  **Order of Operations:**
    *   **Step 1:** Run `ui-ux-pro-max-skill` to generate the system.
    *   **Step 2:** Run `frontend-design-skill` to set the artistic direction.
    *   **Step 3:** Run `impeccable critique + polish` for refinement.
    *   **Step 4:** Run `web-design-guidelines` to audit usability.
    *   **Step 5:** Run `webapp-testing` to validate via mobile/desktop screenshots.

**Visible Claim:** This workflow resulted in an app with zero high-severity accessibility issues and 100% functional mobile layouts without the user writing a single line of code.
