#!/usr/bin/env python3
"""AgentQuest Passport Pictures entrypoint (stdlib only).

Copies the pre-rendered entry.png (built by render.py) to /output/entry.png.
Deterministic: the output is byte-identical to the shipped entry.png.
Runs with zero arguments; resolves inputs from this file's own directory,
never from the current working directory; creates /output itself.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
