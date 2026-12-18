"""Create your private channel repo from channel-template/.

    python youtube-channel-blueprint/tools/new_channel.py my-channel [--handle @me]

Copies channel-template/ to ./my-channel (refuses to overwrite), fills in the handle if given, runs `git init`
and makes the first commit. Then, to put it on GitHub as a PRIVATE repo:

    gh repo create my-channel --private --source my-channel --push
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "channel-template"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name", help="folder to create, e.g. mychannel-channel")
    ap.add_argument("--handle", default="", help="@handle of the channel")
    a = ap.parse_args()
    dst = Path(a.name).resolve()
    if dst.exists():
        sys.exit(f"{dst} already exists: pick another name or delete it first")
    shutil.copytree(TEMPLATE, dst)
    if a.handle:
        cfg = dst / "channel.json"
        d = json.loads(cfg.read_text(encoding="utf-8"))
        d["handle"] = a.handle if a.handle.startswith("@") else "@" + a.handle
        cfg.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=dst, check=True)
    subprocess.run(["git", "add", "-A"], cwd=dst, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "Channel repo from youtube-channel-blueprint"], cwd=dst, check=False)
    print(f"created {dst}\nnext: fill in channel.json + RULES.md, then (private!):\n"
          f"  gh repo create {dst.name} --private --source {dst} --push")


if __name__ == "__main__":
    main()
