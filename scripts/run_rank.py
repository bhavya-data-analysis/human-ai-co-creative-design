import argparse
import subprocess
import sys
from pathlib import Path
import os

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run_id", required=True)
    parser.add_argument("--user_id", required=True)
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parent.parent
    rank_script = project_root / "analysis" / "rank_variants.py"

    env = os.environ.copy()
    env["RUN_ID"] = args.run_id
    env["USER_ID"] = args.user_id

    print(f"[RUN] run={args.run_id}, user={args.user_id}")
    subprocess.run(
        [sys.executable, str(rank_script)],
        check=True,
        env=env
    )

if __name__ == "__main__":
    main()
