#!/usr/bin/env python3

import re
import subprocess
import sys
from pathlib import Path


def ffmpeg_available():
    result = subprocess.run(
        "ffmpeg --help",
        shell=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return result.returncode == 0


def normalize_path(raw_path: str):
    result = (
        raw_path.strip()
        .removeprefix('"')
        .removeprefix("'")
        .removesuffix('"')
        .removesuffix("'")
        .strip()
    )
    result = result.replace(r"\\", "\\")
    result = result.replace(r"//", "/")
    return result


def conversion_stage(file_paths: list[str]):
    for path in file_paths:
        path_obj = Path(path)
        if len(path_obj.suffix) == 0:
            print(f"File '{path}' has no extension")
            exit(1)

    for path in file_paths:
        path_obj = Path(path)
        out_path = str(path_obj.with_suffix(".mp3"))
        subprocess.run(["ffmpeg", "-i", path, "-q:a", "0", out_path], shell=True)
        print(path)


def file_input_stage(initial_paths: list[str]) -> list[str]:
    paths = initial_paths

    if len(paths) == 0:
        path_input = input("Enter file path (drag & drop)\n").strip()
        split = re.findall(r"\'.+?\'|\".+?\"|\S+", path_input)
        split = [x.strip() for x in split]
        split = [x for x in split if len(x) > 0]
        if len(split) == 0:
            exit(1)
        for p in split:
            paths.append(normalize_path(p))

    return paths


def main():
    if not ffmpeg_available():
        print("Error. Make sure ffmpeg is installed and in PATH")
        exit(1)

    initial_paths = sys.argv[1:]
    cli_mode = len(initial_paths) > 0

    while True:
        paths = file_input_stage(initial_paths)
        conversion_stage(paths)
        print()
        if cli_mode:
            exit(0)


if __name__ == "__main__":
    main()
