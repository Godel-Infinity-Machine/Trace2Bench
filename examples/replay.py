"""Exercise the demo's real oracle and verifier on local files (Python 3.11+)."""
import json
import runpy
import subprocess
import sys
import tempfile
from pathlib import Path

TASK = Path(__file__).resolve().parent / "recover-blobs"
verify = runpy.run_path(str(TASK / "tests/test_outputs.py"))["verify"]

def check(label, condition):
    if not condition:
        raise RuntimeError(f"Unexpected result for {label}")
    print(f"PASS {label}")

def main():
    source = TASK / "environment"
    receipt = json.loads((source / "receipts/version.json").read_text())
    check("recorded display-only failure", receipt["content"][0]["text"] == "Action completed.")
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory) / "recovered"
        check("untouched workspace earns zero", not verify(root))
        subprocess.run([sys.executable, TASK / "solution/restore.py", source, root], check=True)
        check("complete oracle", verify(root))
        (root / "reward.txt").write_text("1")
        check("forged reward file cannot raise score", not verify(root))
        (root / "reward.txt").unlink()
        version = root / "src/roller/version.py"
        version.write_text(receipt["content"][0]["text"])
        check("observed wrong answer rejected", not verify(root))
        version.unlink()
        check("partial solution rejected", not verify(root))
        with version.open("wb") as output:
            for line in receipt["structuredContent"]["content"].splitlines(keepends=True):
                output.write(line.encode("utf-8"))
        check("independently restored final state accepted", verify(root))

if __name__ == "__main__":
    main()
