# Trace2Bench

**From Real Agent Failures to Verifiable Benchmark Tasks.**

The best benchmarks are discovered in real work, not invented in isolation.

An independent benchmark-authoring skill for experts developing executable Terminal-Bench proposals. The human chooses the research question, confirms what the agent knew and owns the scoring criteria. The skill uses Roller for scoped local session import, Harbor for execution and Terminal-Bench for review.

```mermaid
flowchart TD
  A[Find a consequential decision] --> B[Extract the task]
  B --> C[Reconstruct the environment]
  C --> D[Roll out a fresh agent]
  D --> E[Verify and refine]
  E -->|Incorrect assumptions| B
  E -->|Environment mismatch| C
```

## One worked validation

[HBM watermark](examples/hbm-watermark/) asks for the exact worst-case physical memory needed by an accelerator plan across legal interleavings of compute, copy and collective queues. A submission must also return a reachable state attaining its bound. The private evaluator checks physical buffer liveness directly. The published quality report compares its design with Terminal-Bench-Science's CPU IPC surrogate task, documents failed validations and identifies limits on what the experiment establishes.

```sh
git clone https://github.com/Godel-Infinity-Machine/Trace2Bench.git trace2bench
cd trace2bench
python validation/check_hbm.py
python validation/check_hbm.py validation/blind_analyzer.py
# With Docker and the Harbor revision pinned in CI:
harbor run -p examples/hbm-watermark -a oracle
harbor run -p examples/hbm-watermark -a nop
python validation/container_controls.py
```

Use Python 3.12. Host checks exercise independent numerical truth. The Harbor trials build the agent and separate verifier images. The container controls execute the independently written solution and deliberately invalid solutions through the actual grading entry point. See the [quality report](examples/hbm-watermark/README.md) and [CI](https://github.com/Godel-Infinity-Machine/Trace2Bench/actions/workflows/validate.yml).

## Author a task from a local session

Install this checkout as `trace2bench` in your agent's skill directory, or open [SKILL.md](SKILL.md) in an authorized local session. Start with one Claude Code or Codex JSONL file. Ask the agent to identify an avoidable decision and show the evidence available at the time. The expert decides whether to proceed. Preserve the raw tool calls, results and later corrections locally; historic sessions cannot restore unrecorded files.

Use the [operator guide](references/upstream.md) for scoped Roller import, ATIF export, Harbor scaffolding, the human-written proposal and official dataset lint. A research-inspired reconstruction must state where it diverges from a historical session. The HBM case uses synthetic plans and a real blind authoring experiment; no private chip project or production failure log is claimed.

## Acknowledgements

The five steps follow 一只bencher's [大bench时代生存指南](https://mp.weixin.qq.com/s/EOcWxAN8fbwHqzJKLchEeg). [Roller](https://github.com/Valen-Team/Roller) supplies session import. [Harbor](https://github.com/harbor-framework/harbor) supplies the task runtime and authoring skill. [TerminalWorld](https://github.com/terminalworld/TerminalWorld) informs execution-driven refinement. [Terminal-Bench](https://github.com/harbor-framework/terminal-bench) governs upstream review, and [Terminal-Bench-Science](https://github.com/harbor-framework/terminal-bench-science) supplies the public calibration reference.

Licensed under [Apache-2.0](LICENSE).
