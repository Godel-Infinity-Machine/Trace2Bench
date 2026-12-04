# Operator guide

## Local session intake

Install Roller in a trusted local Python environment. Version 0.8.0 exposes positional session paths. Start with a single file; omitting it can discover other projects.

```sh
uv tool install roller-agent==0.8.0
roller import "$SESSION" --harness codex --dry-run
roller import "$SESSION" --harness codex --output "$PRIVATE/runs" --run-name case
roller view "$PRIVATE/runs/case"
roller export "$PRIVATE/runs/case" --format atif --output "$PRIVATE/atif"
```

Set SESSION to the authorized native JSONL and PRIVATE to a dedicated local workspace outside this checkout. Use `--harness claude-code` for a Claude Code project session. Inspect each preserved trace.jsonl alongside ACTF/ATIF. Index the selected evidence in the original even if a normalized representation omits fields. Imported sessions cannot recreate an unrecorded working tree. Keep the viewer local. AgentsView is optional for searching a large *authorized* collection. Never point either tool at a whole institutional archive by default.

## Calibrate → Propose → Implement

1. Read the current [guidelines](https://github.com/harbor-framework/terminal-bench/blob/main/docs/task-guidelines.md), [contribution guide](https://github.com/harbor-framework/terminal-bench/blob/main/CONTRIBUTING.md) and a merged [batched evaluation parity task](https://github.com/harbor-framework/terminal-bench/tree/main/tasks/batched-eval-parity). Compare the expertise, deliverable and cost of a false pass. Record the exact upstream SHA.
2. Gather the facts for the author's one-page Google Doc. Include source permission, domain need, avoidable decision, real tools, inputs, outcome checks, evidence of difficulty and what a different valid solution looks like. Use the official template linked in CONTRIBUTING. The author writes the first draft, shares it for comments in the official #tb-tasks channel and agrees on scope with a maintainer.
3. In a checkout of the upstream fork, use Harbor's [create-task](https://github.com/harbor-framework/harbor/blob/main/skills/create-task/SKILL.md) or the [official skills catalog](https://github.com/harbor-framework/skills). Run `harbor task init "<org>/<slug>"` and place the task under tasks/. Set honest author metadata. Keep the hidden grader, reference and trial logs outside the solver build context.
4. Use the project's own [lint rules](https://github.com/harbor-framework/terminal-bench/tree/main/scripts/lint), [implementation rubric](https://github.com/harbor-framework/terminal-bench/blob/main/docs/prompts/task-implementation.toml) and [review automation](https://github.com/harbor-framework/terminal-bench/blob/main/docs/TASK_REVIEW_AUTOMATION.md). The official dataset manifest registers additional lint rules. From the **trusted official checkout**, with the Harbor version specified by its lint workflow, run:

```sh
harbor lint --dangerously-trust-dataset "tasks/$SLUG"
harbor run -p "tasks/$SLUG" -a oracle
harbor run -p "tasks/$SLUG" -a nop
harbor run -p "tasks/$SLUG" -a terminus-2 -m "$AUTHORIZED_MODEL"
```

Inspect each trial's exception_info, verifier reward and trajectory. Preserve receipts privately. Only the human opens an upstream PR after approval, enables maintainer edits, and explains the design and AI assistance. A green local run alone does not establish eligibility.

## Reuse decisions

| Upstream | Implementations inspected | How to reuse |
|---|---|---|
| [TerminalWorld](https://github.com/terminalworld/TerminalWorld/tree/a8ff3fc79e51d420ec7cc9dc0994aaac216906da) | data_filtering/detect_pii.py, task_synthesis/{generate_instruction,extract_solution}.py, environment_building/{analyze_recording,build_environment}.py, test_generation/{generate_tests,refine_task}.py and its refiner skill | Use scan_transcript locally over readable publication inputs as an initial pattern check. Hand an authorized Harbor draft to test_generation/skill/SKILL.md for all-pass, nop and partial refinement. Its synthesis expects recording-derived inputs and an LLM; do not feed an agent failure log to a success-trace extractor. Keep failed attempts and corrections. Human authors can use its environment signal inventory and final-state testing strategy without adopting its pipeline. |
| [Roller](https://github.com/Valen-Team/Roller/tree/81e23786940898edfe55c04d30cf9d17260a7a31) | src/roller/importer.py, cli/parser.py, cli/commands.py and tests/test_importer.py | Native import, view and export are upstream commands. There is no Trace2Bench parser. |
| [Harbor](https://github.com/harbor-framework/harbor/tree/e4f44eea8e64182bc86172d081b8e7269bfefad1) | create-task, task config and oracle agent | Scaffold, run clean jobs, isolate verifier, record trials. |
| [Terminal-Bench](https://github.com/harbor-framework/terminal-bench/tree/b96400ff726b52456e01faff34bede711924d41f) | contribution policy, tasks, prompts, dataset manifest, lint and CI | Owns contribution decisions and review standards. |
| [AgentsView](https://github.com/kenn-io/agentsview) | Optional session discovery | No runtime dependency. |

The four core projects and Harbor's skills catalog use Apache-2.0. AgentsView uses MIT. This project uses Apache-2.0. The public receipt's tiny upstream source payload is attributed in NOTICE. The five-step method is credited to 一只bencher, [大bench时代生存指南](https://mp.weixin.qq.com/s/EOcWxAN8fbwHqzJKLchEeg). The supplied PDF stays with its owner.
