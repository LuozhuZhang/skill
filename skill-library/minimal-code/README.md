# minimal-code

An [Agent Skill](https://agentskills.io) that makes coding agents deliver the
smallest correct change: start from the observable outcome and its real caller,
reuse existing owners, avoid speculative abstractions, verify proportionately,
and remove excess before reporting.

## Layout

| Path | Purpose |
| --- | --- |
| `SKILL.md` | The skill, loaded when it triggers |
| `references/ml.md` | Extra checks, read only for ML, numerical and data-pipeline code |
| `evals/` | Maintenance only: scenarios, their small projects and trigger queries |

The projects under `evals/files/` are fixtures that agents edit during evals,
not tests of this repository.

## Install

Install only `SKILL.md` and `references/`, for example into
`~/.claude/skills/minimal-code/` for Claude Code, or into a directory listed in
Open Machine's `[skills] roots`. Repository rules such as `AGENTS.md` always
take precedence.

## Change the skill

Every rule must change agent behavior; delete text that does not. Keep
`SKILL.md` under 1,000 words and move detail into `references/`.

1. Add or update a scenario that fails without the change. Keep
   `preserve-needed-validation` and `keep-unique-test` even though they rarely
   differ: they guard against the skill making agents over-minimize.
2. For each scenario, run the agent on a fresh copy of its `evals/files/`
   project at least three times each with the current skill, the changed skill
   and no skill, outside any repository and with no other instructions, skills
   or memory loaded. Run each trigger query as written with the skill installed.
3. Grade each diff and report against the expectations. Keep the change only if
   the skill's pass rate improves without regressions.
4. When the change could affect code size, also run
   [Ponytail's agentic benchmark](https://github.com/DietrichGebert/ponytail/tree/main/benchmarks/agentic)
   with the current and changed skill as extra arms; lines and hidden checks
   must not get worse.
