# Evaluation suite

This folder contains scenario rubrics for all pack skills and command prompts. Automated checks verify inventory coverage and stable source requirements. Each scenario also has a behavior rubric with pass and fail criteria for output review. Automated checks do not prove runtime behavior, design quality, or artistic success.

Subcommand checks cover the declared operation menus, shared routing instructions, and installed native references. Representative user scenarios should also be exercised in each client: a focused operation, an ordered sequence, `/help`, an unknown operation, and an unavailable sibling prompt. These static checks do not establish that a client registers slash syntax or follows the instructions at runtime.

The 2026-11-29 source review covered all 13 skills and 13 command prompts. It identified gaps in shared context reuse, conversational intake, proportionate exploration/approval gates, and specialist handoffs; these were addressed in the current prompt files. `results/simulated-skill-runs.md` and `results/simulated-command-runs.md` record client-independent agent-model simulations, self-grades, and a separate rubric review. They test instruction clarity against simulated first responses only; they do not show native client discovery, real artifact quality, or independent model behavior. Reviewer findings and remediation are summarized in `reviews/2026-11-29-source-review.md`.

Run from the repository root:

```bash
python -m unittest discover -s evaluation -p 'test_*.py' -v
```

When running an agent evaluation, provide the scenario trigger and relevant project context, inspect the complete response, then score every rubric pass/fail item with a short evidence quote. Record model, client/version, date, prompt version, score, and reviewer. Do not infer a pass from a keyword. If a skill or command is renamed or added, update `scenarios.json`; coverage fails when a pack file lacks a scenario.

For a cross-client release evaluation, run each case through the native skill/prompt discovery path in Hermes, Claude Code, Codex, OpenCode, and T3 Code where available. Do not count a Markdown source check as proof of discovery or invocation. Save one run record per case/client; mark unsupported or unconfigured clients `not run`, and report behavior, discovery, tool-use, and visual-output findings separately.
