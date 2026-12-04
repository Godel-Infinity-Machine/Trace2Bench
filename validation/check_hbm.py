"""Repeat the scientific checks locally, without Harbor or Linux-specific isolation."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

TASK = Path(__file__).resolve().parents[1] / "examples/hbm-watermark"
spec = importlib.util.spec_from_file_location("plans", TASK / "tests/plans.py")
plans = importlib.util.module_from_spec(spec)
spec.loader.exec_module(plans)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("program", type=Path, nargs="?", default=TASK / "solution/analyze.py")
    parser.add_argument("--seed", type=int, default=731)
    args = parser.parse_args()
    count = 0
    for label, plan, truth in plans.cases(args.seed):
        output = subprocess.run([sys.executable, "-I", args.program], input=json.dumps(plan),
                                capture_output=True, text=True, check=True, timeout=5)
        result = json.loads(output.stdout)
        if (type(result.get("peak_bytes")) is not int or result["peak_bytes"] != truth
                or not isinstance(result.get("cut"), list) or plans.score(plan, result["cut"]) != truth):
            raise ValueError(f"{label}: invalid result {result}")
        count += 1
    print(f"{count} plans accepted, seed {args.seed}")

if __name__ == "__main__":
    main()
