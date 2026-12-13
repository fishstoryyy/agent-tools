# Agent Tools

[![Validate](https://github.com/fishstoryyy/agent-tools/actions/workflows/validate.yml/badge.svg)](https://github.com/fishstoryyy/agent-tools/actions/workflows/validate.yml)

Personal open-source toolkit for agent skills and other agentic tools.

## Repository Layout

```text
agent-tools/
  skills/
    adversarial-review/
      SKILL.md
      agents/openai.yaml
    align/
      SKILL.md
      agents/openai.yaml
    alignment-round/
      SKILL.md
      agents/openai.yaml
    budget-grill-me/
      SKILL.md
      agents/openai.yaml
    build-context-to-do-something/
      SKILL.md
      agents/openai.yaml
    codex-wording-review/
      SKILL.md
      agents/openai.yaml
      references/codex-source-map.md
    context-handoff/
      SKILL.md
      agents/openai.yaml
    create-session-handoff/
      SKILL.md
      agents/openai.yaml
    explain-like-rookie/
      SKILL.md
      agents/openai.yaml
    grill-me/
      SKILL.md
      agents/openai.yaml
    grill-me-companion/
      SKILL.md
      agents/openai.yaml
    grill-me-full/
      SKILL.md
      agents/openai.yaml
    grill-the-goal/
      SKILL.md
      agents/openai.yaml
    grill-me-light/  # Intent and acceptance-contract grilling
      SKILL.md
      agents/openai.yaml
    mastermind/
      SKILL.md
      agents/openai.yaml
    orca-two-agent-loop/
      SKILL.md
      agents/openai.yaml
    polish-prompt/
      SKILL.md
      agents/openai.yaml
    prepare-adversarial-review/
      SKILL.md
      agents/openai.yaml
    prepare-adversarial-review-light/
      SKILL.md
      agents/openai.yaml
    prepare-independent-review/
      SKILL.md
      agents/openai.yaml
    prepare-transcript/
      SKILL.md
      agents/openai.yaml
      scripts/prepare_transcript.py
    session-companion/
      SKILL.md
      agents/openai.yaml
      scripts/
        parse_session.py
        codex_session.py
        test_parse_session.py
        test_codex_session.py
    session-context/
      SKILL.md
      agents/openai.yaml
      scripts/
        parse_session.py
        codex_session.py
        test_parse_session.py
        test_codex_session.py
    settle/
      SKILL.md
      agents/openai.yaml
    solidify/
      SKILL.md
      agents/openai.yaml
      references/goal-schema.md
      scripts/validate-goal.py
    specify-to-spec/  # Complete specs with consequential user choices and agent-resolved details
      SKILL.md
      agents/openai.yaml
    strategize/
      SKILL.md
      agents/openai.yaml
    task-story/
      SKILL.md
      agents/openai.yaml
    teach-me/
      SKILL.md
      agents/openai.yaml
    to-goal/
      SKILL.md
      agents/openai.yaml
      scripts/validate-goal.py
    to-spec/  # Lean outcome and acceptance-criteria specs
      SKILL.md
      agents/openai.yaml
      scripts/validate-spec.py
  tools/
  templates/
  docs/
  scripts/
```

## Skills

| Skill | Description |
| --- | --- |
| [`adversarial-review`](skills/adversarial-review/SKILL.md) | Inline, evidence-grounded stress testing for plans, designs, and implementations. |
| [`align`](skills/align/SKILL.md) | Thorough investigation and interview that builds on prior context and settled decisions, uses concrete layout and interaction walkthroughs to build user understanding, minimizes missed material questions, and surfaces material discoveries during implementation. |
| [`alignment-round`](skills/alignment-round/SKILL.md) | Starts by stating what the agent thinks the user wants, then asks questions to refine that intent before work begins. If material decisions remain after 15 questions, the user can choose to continue. |
| [`budget-grill-me`](skills/budget-grill-me/SKILL.md) | Budgeted interview (at most six questions) to sharpen the intent behind a prompt, plan, or design; ranks open decisions by expected value and stops early once nothing more would change what the agent does. |
| [`build-context-to-do-something`](skills/build-context-to-do-something/SKILL.md) | Minimum-sufficient context prompts for capable fresh agents performing user-specified tasks. |
| [`codex-wording-review`](skills/codex-wording-review/SKILL.md) | Explicit-only, source-grounded review of prompt or skill wording for natural fit with Codex CLI conventions; resolves delivery channel, referent binding, mechanism pinning, and convention collisions against the exact model and prompt set the user runs. |
| [`context-handoff`](skills/context-handoff/SKILL.md) | Tight, self-contained prompts for handing work to a fresh agent or session. |
| [`create-session-handoff`](skills/create-session-handoff/SKILL.md) | Durable workspace handoffs for continuing active work in a fresh session. |
| [`explain-like-rookie`](skills/explain-like-rookie/SKILL.md) | Source-verified, rookie-friendly explanations that pair claims with their practical significance and use concrete examples or a TL;DR when helpful. |
| [`grill-me`](skills/grill-me/SKILL.md) | Lean, unbudgeted interview that settles every material decision or ambiguity before acting, strengthening the user's thinking while integrating motivation, preferences, and taste. |
| [`grill-me-companion`](skills/grill-me-companion/SKILL.md) | Deprecated — superseded by [`session-companion`](skills/session-companion/SKILL.md). Read-only coaching for understanding and steering a separate Claude Code or OMP session. |
| [`grill-me-full`](skills/grill-me-full/SKILL.md) | Thorough, unbudgeted interview to sharpen a request, plan, design, or prompt intent; uses concrete layout and interaction walkthroughs, ranks open decisions by expected value, and continues until the agent and user share the same understanding. |
| [`grill-the-goal`](skills/grill-the-goal/SKILL.md) | Goal-focused interviewing that produces decision-ready briefs by clarifying relevant context, actors, sources, outcomes, success evidence, tradeoffs, constraints, and unknowns without entering implementation planning. |
| [`grill-me-light`](skills/grill-me-light/SKILL.md) | Budgeted interview (at most ten questions) that aligns intent and defines an evidence-backed acceptance contract before execution, then maps each criterion to validation results. |
| [`mastermind`](skills/mastermind/SKILL.md) | Explicit-only investigative thought partnership that helps uncover the underlying long-term objective and choose the best-supported direction toward it, without closing detailed implementation decisions. |
| [`orca-two-agent-loop`](skills/orca-two-agent-loop/SKILL.md) | Orca-native manager-engineer workflow with adversarial plan and implementation review. |
| [`polish-prompt`](skills/polish-prompt/SKILL.md) | Explicit-only prompt editing that checks source materials, asks for useful context the user may have left unstated, and turns drafts or rough notes into one copy-ready prompt in the user’s voice for another agent. |
| [`prepare-adversarial-review`](skills/prepare-adversarial-review/SKILL.md) | Closed-loop review handoff with a context dossier, canonical Markdown report, and concise relay prompts. |
| [`prepare-adversarial-review-light`](skills/prepare-adversarial-review-light/SKILL.md) | Lightweight closed-loop handoff with concise prompts and a canonical Markdown review report. |
| [`prepare-independent-review`](skills/prepare-independent-review/SKILL.md) | Explicit-only, short review prompt conveying the original problem and constraints; asks the reviewer to reason independently before inspecting the implementation. |
| [`prepare-transcript`](skills/prepare-transcript/SKILL.md) | Explicit-only. Writes a Claude Code session's whole conversation (every user and Claude message since the first, across compactions, with tool calls removed) to one text file, and gives a paste-ready first message for a fresh session. An alternative to `/compact` that keeps every word. |
| [`session-companion`](skills/session-companion/SKILL.md) | Live coach for a separate Claude Code, Codex, or OMP session: reconstructs dialogue, supports refreshes and Codex thread UUIDs, and helps you understand and steer the conversation. Allows isolated temporary research without modifying project/session files or messaging the other agent. |
| [`session-context`](skills/session-context/SKILL.md) | Explicit-only context loading from another Claude Code, Codex, or OMP session, followed by the current task. Accepts a JSONL path or Codex thread UUID. |
| [`settle`](skills/settle/SKILL.md) | Explicit-only, rigorous interviewing that turns a software-engineering request into a decision-ready goal artifact without planning or implementation. |
| [`solidify`](skills/solidify/SKILL.md) | Resolve every material change decision, then create a validated `goal/v1` contract in a goal-only Git commit ready for goal-driven implementation. |
| [`specify-to-spec`](skills/specify-to-spec/SKILL.md) | Explicit-only interview that settles consequential task and execution-design choices with the user, resolves routine details, builds understanding through layout, interface, and workflow walkthroughs, and writes a complete specification revised until approved. |
| [`strategize`](skills/strategize/SKILL.md) | Thorough, unbudgeted interview to sharpen a request, plan, design, or prompt intent; ranks open decisions by expected value and continues until the agent and user share the same understanding. Settles the strategic "how" and leaves tactical choices to whoever carries out the implementation. |
| [`task-story`](skills/task-story/SKILL.md) | Explicit-only updates that append one or more succinct logical checkpoints to a shared storyline across coding sessions, preserving earlier entries. |
| [`teach-me`](skills/teach-me/SKILL.md) | Evidence-grounded teaching that builds a deep, plain-language mental model, explains each claim's implications, and commits to judgments with honest caveats. |
| [`to-goal`](skills/to-goal/SKILL.md) | Explicit-only final gate that turns settled session decisions into an uncommitted, validated `goal.md` while preserving implementer freedom. |
| [`to-spec`](skills/to-spec/SKILL.md) | Explicit-only synthesis of settled decisions into a lean, validated, uncommitted `spec.md`: outcome and acceptance criteria, material boundaries as needed, and implementation and proof methods left open unless required. |

## Install

Install a skill from the published GitHub repo:

```bash
npx skills@latest add fishstoryyy/agent-tools --skill adversarial-review
npx skills@latest add fishstoryyy/agent-tools --skill align
# Pre-work alignment (initial ten-question budget, user-approved extensions)
npx skills@latest add fishstoryyy/agent-tools --skill alignment-round
npx skills@latest add fishstoryyy/agent-tools --skill budget-grill-me
npx skills@latest add fishstoryyy/agent-tools --skill build-context-to-do-something
npx skills@latest add fishstoryyy/agent-tools --skill codex-wording-review
npx skills@latest add fishstoryyy/agent-tools --skill context-handoff
npx skills@latest add fishstoryyy/agent-tools --skill create-session-handoff
npx skills@latest add fishstoryyy/agent-tools --skill explain-like-rookie
npx skills@latest add fishstoryyy/agent-tools --skill grill-me
# Deprecated — superseded by session-companion
npx skills@latest add fishstoryyy/agent-tools --skill grill-me-companion
npx skills@latest add fishstoryyy/agent-tools --skill grill-me-full
npx skills@latest add fishstoryyy/agent-tools --skill grill-the-goal
# Intent and acceptance-contract grilling (at most ten questions)
npx skills@latest add fishstoryyy/agent-tools --skill grill-me-light
npx skills@latest add fishstoryyy/agent-tools --skill mastermind
npx skills@latest add fishstoryyy/agent-tools --skill orca-two-agent-loop
npx skills@latest add fishstoryyy/agent-tools --skill polish-prompt
npx skills@latest add fishstoryyy/agent-tools --skill prepare-adversarial-review
npx skills@latest add fishstoryyy/agent-tools --skill prepare-adversarial-review-light
npx skills@latest add fishstoryyy/agent-tools --skill prepare-independent-review
# Claude Code only
npx skills@latest add fishstoryyy/agent-tools --skill prepare-transcript
# Claude Code, Codex (JSONL path or thread UUID), and OMP
npx skills@latest add fishstoryyy/agent-tools --skill session-companion
npx skills@latest add fishstoryyy/agent-tools --skill session-context
npx skills@latest add fishstoryyy/agent-tools --skill settle
npx skills@latest add fishstoryyy/agent-tools --skill solidify
# Complete spec: user settles consequential choices; agent resolves routine details
npx skills@latest add fishstoryyy/agent-tools --skill specify-to-spec
npx skills@latest add fishstoryyy/agent-tools --skill strategize
npx skills@latest add fishstoryyy/agent-tools --skill task-story
npx skills@latest add fishstoryyy/agent-tools --skill teach-me
npx skills@latest add fishstoryyy/agent-tools --skill to-goal
# Lean spec: outcome, acceptance criteria, and any material boundaries
npx skills@latest add fishstoryyy/agent-tools --skill to-spec
```

To list available skills before installing:

```bash
npx skills@latest add fishstoryyy/agent-tools -l
```

Local CLI discovery can be tested with:

```bash
npx skills@latest add . -l
```

Published discovery and installation were verified on August 11, 2026 (12 skills, including `budget-grill-me` and `session-companion`). Re-verify them after each release.

### Local Development

To use this checkout as the live source for both Codex and Claude Code:

```bash
npm run link:skills
```

This safely backs up existing installations, links every repo skill into `~/.agents/skills` for Codex and `~/.claude/skills` for Claude Code, and detaches these development links from the global Skills CLI update lock. Dedicated entries with the same name under `~/.codex/skills` are reported but left untouched because their provenance is unknown. Edits under `skills/` then become available without reinstalling. Re-run the command after adding or removing a skill.

Check the links without changing anything:

```bash
npm run check:skill-links
```

Test the linking workflow in isolated temporary home directories:

```bash
npm run test:skill-links
```

## Validate

Run:

```bash
npm run validate:skills
```

This checks that every skill folder under `skills/` has a valid `SKILL.md`,
required frontmatter, matching folder/name values, aligned Claude Code and Codex
invocation policies, and valid resource folders.

## Release Checklist

See [`docs/release-checklist.md`](docs/release-checklist.md).

## Publishing

See [`docs/publish-to-github.md`](docs/publish-to-github.md) for the GitHub publish and install-verification flow.

## License

MIT. See [`LICENSE`](LICENSE).
