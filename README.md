# Trace2Bench

**From Real Agent Failures to Verifiable Benchmark Tasks.**

The best benchmarks are discovered in real work, not invented in isolation.

Trace2Bench is a local-first authoring skill for domain experts preparing contributions to Terminal-Bench. Start with a real agent decision, identify what the solver could have known, then build an environment where a different solution can be judged on its outcome. The expert owns the task boundary and the grading decision.

```mermaid
flowchart TD
  A[Find a real failure] --> B[Extract the decisive slice]
  B --> C[Reconstruct the environment]
  C --> D[Run a fresh agent]
  D --> E[Verify and refine]
  E -->|Missing context| C
  E -->|Wrong task boundary| B
  E -->|Expert review| F[Proposal evidence]
```

## Quick start

Clone the skill into your local agent's skills directory, or open SKILL.md directly in an authorized local authoring session.

```sh
git clone https://github.com/Godel-Infinity-Machine/Trace2Bench.git trace2bench
cd trace2bench
python examples/replay.py
```

The replay needs Python 3.11+ and no network, API key or container. It executes the reference implementation and exercises the real artifact grader. For a new case, point the skill at **one authorized local file**:

> Use trace2bench on this session. Identify the earliest avoidable decision and show me the evidence available before it. Stop after candidate selection so I can decide whether the engineering problem is worth measuring.

Claude Code and Codex native JSONL are handled by Roller. Existing ATIF can be inspected directly when the raw source remains available. The [operator guide](references/upstream.md) gives scoped import, viewer and ATIF export commands, proposal requirements, official lint and independent model rollout commands.

## Worked example

A document read appeared to contain only a success acknowledgement. Inspecting the paired structured payload recovered the missing content. The public [evidence slice](examples/evidence.md) reproduces that actual decision on a licensed GitHub source file. The [Harbor task](examples/recover-blobs/) asks a solver to deliver byte-exact files. It includes one genuine public response and three labeled controls. A fresh agent solved it on the host. Treat this as a calibration example; a professional candidate also needs evidence of difficulty and domain value.

With Docker running and Harbor installed:

```sh
harbor run -p examples/recover-blobs -a oracle
harbor run -p examples/recover-blobs -a nop
```

Inspect the trial results for a completed verifier, reward 1 for the oracle and 0 for nop. For an independent model trial, use the operator guide with an authorized provider and budget.

## Human review and limits

The author selects the case, confirms prior knowledge and disclosure rights, sets acceptable outcomes and writes the first and final drafts for upstream. Raw sessions, unpublished work, credentials and unapproved files stay local. An import cannot retrieve files that were never recorded. A single successful or failed trial cannot establish difficulty. Automated secret scanning cannot establish publication rights.

Trace2Bench is independent of Terminal-Bench. A public demonstration does not confer upstream approval. Actual contributions follow the maintainers' Calibrate → Propose → Implement process.

## Acknowledgements

The workflow follows 一只bencher's [five-step authoring method](https://mp.weixin.qq.com/s/EOcWxAN8fbwHqzJKLchEeg). [Roller](https://github.com/Valen-Team/Roller) imports sessions; [Harbor](https://github.com/harbor-framework/harbor) supplies the task runtime and creator skill. [TerminalWorld](https://github.com/terminalworld/TerminalWorld) informs recording analysis and execution-driven refinement. [Terminal-Bench](https://github.com/harbor-framework/terminal-bench) owns its quality rubric and contribution process. See the [implementation references](references/upstream.md) and [license notices](NOTICE).
