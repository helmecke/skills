"""Measure the static prompt footprint; no model, tokenizer, or vault access."""

import argparse
import re
import subprocess
from pathlib import Path


PACKAGE = Path(__file__).resolve().parents[1]
WORKFLOWS = ("ask", "ingest", "refine", "research", "rethink", "reweave")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", help="Read skill sources from this Git revision")
    args = parser.parse_args()
    totals = [0, 0]
    print("Skill                   Description chars  SKILL.md UTF-8 bytes")
    for workflow in (*WORKFLOWS, "openchamber"):
        name = f"vault-{workflow}"
        path = PACKAGE / ".apm" / "skills" / name / "SKILL.md"
        if args.ref:
            git_path = f"packages/vault/{path.relative_to(PACKAGE).as_posix()}"
            if workflow == "openchamber":
                exists = subprocess.run(
                    ["git", "cat-file", "-e", f"{args.ref}:{git_path}"],
                    cwd=PACKAGE, capture_output=True,
                )
                if exists.returncode:
                    continue
            text = subprocess.check_output(
                ["git", "show", f"{args.ref}:{git_path}"], cwd=PACKAGE
            ).decode("utf-8").replace("\r\n", "\n")
        else:
            if workflow == "openchamber" and not path.exists():
                continue
            text = path.read_text(encoding="utf-8")
        description = re.search(r"^description: (.+)$", text.split("---", 2)[1], re.M)[1]
        counts = (len(description), len(text.encode("utf-8")))
        if workflow in WORKFLOWS:
            totals = [sum(pair) for pair in zip(totals, counts)]
        print(f"{name:<24} {counts[0]:>16} {counts[1]:>20}")
        if workflow == "ask":
            depth_gate = "Unless depth is already explicit, ask" in text
    print(f"{'Six-workflow total':<24} {totals[0]:>16} {totals[1]:>20}")
    print(f"Unconditional depth prompt when depth is unspecified (legacy wording): {depth_gate}")


if __name__ == "__main__":
    main()
