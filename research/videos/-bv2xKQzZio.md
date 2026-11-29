Starting video analysis...
Full analysis result saved to: D:\Work\AI\Projects\Hermes Design Pack\video_-bv2xKQzZio_analysis_20261129_110021.md
Note: This tool performs AI-based visual and audio analysis, not verbatim transcription. For detailed speech transcription, use `manus-speech-to-text` instead.
Analysis result:

Based on a careful examination of the video provided, here is the analysis of the AI design toolkit and workflow:

### 1. Creator and Title
*   **Creator:** Leon Lin (Leonxnx on GitHub), featured by the YouTube channel **AI Labs** (@AILABS-393).
*   **Toolkit Name:** The "Cook" skill (and the "Taste-skill" repository).

### 2. Tools, Repositories, and Commands
**Identifiable Coding Agents:**
*   Claude Code, Cursor, Codex, GitHub Copilot, Windsurf.

**Repositories/Tools Mentioned:**
*   `Leonxnx/taste-skill` (Design skill for agents)
*   `Leonxnx/cook` (The comprehensive design-loop skill)
*   `vercel-labs/agent-browser` (Browser automation for agents)
*   `INSANE0777/Awwwards-mcp` (Design inspiration server)
*   `inspo` (MCP for production site references)
*   `metalbear-co/mirrord` (Connects local agent code to live staging clusters)

**Installation Commands:**
*   **Inspo MCP:** `npx -y inspo-mcp install`
*   **Awwwards MCP:** 
    *   `claude mcp add awwwards -- npx -y awwwards-mcp`
    *   `codex mcp add awwwards -- npx -y awwwards-mcp`
*   **Agent Browser:** `npm install -g agent-browser` then `agent-browser install`
*   **Cook Skill:** `npx skills add Leonxnx/cook`

**File Paths and Structures:**
*   `/designs/`: `index.html`, `a-night.html`, `b-daylight.html`, `shared/base.css`.
*   `/cook/`: `BRIEF.md`, `ROUNDS.md`, `SHOTS.md`, `patterns.md`, `photos-sheet.jpg`.
*   `/cook/harness/`: `grade.py`, `color_check.py`, `critic-prompt.md`.

### 3. Workflow and Design-Quality Loop
The video outlines a specific 8-step workflow called the **"Cook Loop"**:
1.  **Reference-Heavy Prompting:** Use 9–12 reference images and short text prompts.
2.  **Target Selection:** Generate multiple mockups (e.g., "A-Night," "B-Daylight") to choose a target before the real build.
3.  **Numerical Benchmarking:** Explicitly tell the agent to "aim for 99.9%" similarity to references.
4.  **Time Investment:** Allow the agent to run for hours (20 hours vs. 20 minutes) to increase quality.
5.  **Banning "Slop":** Provide a list of banned AI-default patterns (beige backgrounds, purple gradients, generic fonts).
6.  **Step-by-Step Construction:** Build the static design first, verify layout/spacing, then add animations.
7.  **Annotated Feedback:** Use screenshots with red-circle annotations to provide specific visual feedback.
8.  **Independent Review:** Use a secondary agent (e.g., GPT-4o or a fresh Claude session) with "no context" to judge the work against the quality bar.

### 4. Examples and Decision Criteria
*   **Decision Criteria:** The "judge" agent uses a score (e.g., 9.2/10) to decide if the loop continues.
*   **Examples:** A fitness app landing page with side-by-side variations, an art gallery site with frame-by-frame animation analysis, and a restaurant site built using the Inspo library.
*   **Slop Patterns:** "Initial_avatar_palette," "tinted_pill_pair," "identical white cards everywhere."

### 5. Caveats and Limitations
*   **Token Usage:** High-quality runs are "token-heavy" and can consume plan limits quickly. 
*   **Time Limits:** Without a cap, the "Cook" skill defaults to a minimum of 8 hours for a polished build.
*   **Visual Capability:** Agents cannot "see" the picture in a user's head; they must have external visual references.
*   **3D Complexity:** Achieving 99.9% match for interactive 3D elements (like mouse-tracking heads) is noted as "probably not possible" in a single pass.

### 6. Short Quotes
*   "The references carry most of the quality in your prompt. The text stuff 'barely' matters." [01:00]
*   "Match the references as closely as possible (aim for 99.9%)." [05:15]
*   "The same model gives you something completely different in 20min vs 20h." [07:46]
*   "The agent that built something is the worst judge of its own work." [11:56]
*   "Rate it with subagents that have no context. Don't stop before it reaches 9.2/10." [12:10]

---

### Actionable Methods for Toolkit
1.  **`set-benchmarks`**: Define a numerical quality target (9.2/10) and a list of banned CSS patterns.
2.  **`fetch-inspo`**: Connect to Awwwards or Inspo MCPs to pull 9+ reference screenshots for a new project.
3.  **`generate-mockups`**: Create three distinct static HTML variations to select a "target" design.
4.  **`run-cook-loop`**: Execute the iterative Build -> Compare -> Critique cycle with a specified time limit (e.g., 4h, 8h).
5.  **`independent-review`**: Spawn a fresh agent instance to analyze the final `index.html` against the `BRIEF.md` and references.
