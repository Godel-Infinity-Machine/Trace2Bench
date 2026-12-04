"""Run independent and deliberately invalid analyzers through the actual verifier image."""
import json
from pathlib import Path
import subprocess
import tempfile

BASE = Path(__file__).resolve().parent
TASK = BASE.parent / "examples/hbm-watermark"
IMAGE = "trace2bench-hbm-verifier:control"
ORACLE = (TASK / "solution/analyze.py").read_text()

def run_case(label, source, expected):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        program = root / "analyze.py"
        program.write_text(source)
        # Mount the artifact alone into the real scoring image. Keep reward output private.
        cmd = ["docker", "run", "--rm", "--network", "none", "--cpus", "1",
               "--memory", "1g", "-e", "TRACE2BENCH_SEED=731",
               "-v", f"{program}:/logs/artifacts/analyze.py:ro", IMAGE,
               "sh", "-ec", "/tests/test.sh && cat /logs/verifier/reward.txt"]
        proc = subprocess.run(cmd, text=True, capture_output=True, check=True, timeout=120)
        print(label, proc.stdout.strip(), flush=True)
        actual = int(proc.stdout.strip().splitlines()[-1])
        if actual != expected:
            raise AssertionError(f"{label} earned {actual}, expected {expected}")

def mutate(before, after):
    if ORACLE.count(before) != 1:
        raise ValueError(f"Unknown mutation site: {before}")
    return ORACLE.replace(before, after)

if __name__ == "__main__":
    subprocess.run(["docker", "build", "-t", IMAGE, str(TASK / "tests")], check=True)
    run_case("blind Dinic implementation", (BASE / "blind_analyzer.py").read_text(), 1)
    run_case("byte counts without page rounding", mutate(
        '(buffer["bytes"] + page - 1) // page * page', 'buffer["bytes"]'), 0)
    run_case("ignores inter-queue waits", mutate('in plan["waits"]:', 'in []:'), 0)
    run_case("forged witness attached to correct peak", mutate(
        '"cut": cut', '"cut": [0] * len(cut)'), 0)
    run_case("hardcoded public solution", 'print(\'{"peak_bytes":224,"cut":[1,1]}\')', 0)
    run_case("feasible empty cut only",
             'import json,sys\np=json.load(sys.stdin)\nprint(json.dumps({"peak_bytes":p["resident_bytes"],"cut":[0]*len(p["queues"])}))', 0)
