---
title: Command and Subcommand Routing
summary: Portable syntax and execution rules for focused design operations.
---

# Command and subcommand routing

Commands and subcommands are instructions interpreted by an agent, not executable programs or automatically registered client commands. A request such as `/ui-design /flow Improve checkout` means: load the `ui-design` prompt, select its `flow` operation, and use the remaining text as the task. If the client intercepts slash syntax or cannot load the prompt, use its native skill invocation or ordinary language, for example “Use UI Design's flow operation to improve checkout.” The agent must have the prompt in context; naming it alone does not guarantee activation.

Each command lists its supported subcommands. `/help` lists them without starting work; when no subcommand is provided, follow the existing full command. A listed operation scopes work to that outcome, including only prerequisite investigation and validation needed to do it responsibly. Do not run unrelated stages merely because the full command contains them. Preserve existing instructions about evidence, authorization, quality and honest reporting. A full command runs only when requested or when no subcommand is provided.

Accept an ordered sequence of operations for the same command, for example `/logo-pro /concepts /stress-test for a cafe`. Share the brief and outputs between them, run dependent operations in order, and skip or mark blocked an operation if its input cannot be obtained. If the user names an unsupported operation, show supported choices and ask which one they mean; do not silently run the full workflow. If an operation is ambiguous, ask only for the choice that changes the result. Respect natural-language instructions, explicit user scope, tool availability and the host's higher-priority rules.

Some operations route to a sibling command. Read the named command when available and execute the relevant scoped instructions with the existing context, not a second full intake. If it cannot be loaded, use the operation description and available relevant skills, and disclose any material limitation. Do not claim that a sibling command, tool, test, agent, approval or artifact exists or ran without evidence. Delegation is optional and requires host support and authorization.

Portable installation maps `commands/` to `.commands/` and `knowledge-base/` to `.skills/knowledge-base/`. Native packaging rewrites explicit backticked file references to bundled `references/` paths. This syntax is a pack convention; actual slash registration, argument passing and discovery depend on the host and have not been verified for every client.
