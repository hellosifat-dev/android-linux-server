"""Offline structural test for the documented CVCG kernel snapshot."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


def run(*args):
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"{args[0]} failed: {result.stderr[-1200:]}")
    return result.stdout.strip(), result.stderr.count("Warning (")


def check(source, out, jobs):
    arm = source / "arch/arm64"
    dts = arm / "boot/dts"
    board = dts / "samsung/palette/p3q"
    rules = (board / "Makefile").read_text()
    config = (arm / "configs/vendor/p3q_usa_singlew_defconfig").read_text().splitlines()
    for key in ("DEVTMPFS", "FHANDLE"):
        if f"# CONFIG_{key} is not set" not in config:
            raise ValueError(f"Unexpected {key} setting for CVCG")
    bases = []
    for name in ("lahaina", "lahaina-v2", "lahaina-v2.1"):
        base = out / (name + ".dtb")
        text, _ = run("cpp", "-nostdinc", "-I", source / "include", "-undef",
                      "-D__DTS__", "-x", "assembler-with-cpp", dts / f"vendor/qcom/{name}.dts")
        expanded = out / (name + ".i")
        expanded.write_text(text)
        _, warnings = run("dtc", "-@", "-I", "dts", "-O", "dtb", "-o", base, expanded)
        print(name, "warnings", warnings, flush=True)
        bases.append(base)

    pairs = []
    for start, end in ((2, 2), (3, 4), (5, 6), (7, 8), (9, 10), (11, 15), (16, 32)):
        name = f"p3q_usa_singlew_w00_r{start:02d}"
        overlay = out / (name + ".dtbo")
        _, warnings = run("dtc", "-I", "dts", "-O", "dtb", "-o", overlay, board / (name + ".dts"))
        for prop, expected in (("dtbo-hw_rev", start), ("dtbo-hw_rev_end", end)):
            if run("fdtget", "-t", "u", overlay, "/", prop)[0] != str(expected):
                raise ValueError(f"{name} unexpected {prop}")
        print(name, "warnings", warnings, flush=True)
        rule = re.search(rf"^{re.escape(overlay.name)}-base\s*:=([^#\n]+)", rules, re.M)
        for base in bases:
            if not rule or base.name not in [Path(p).name for p in rule[1].split()]:
                raise ValueError(f"Missing pairing for {base.name} and {name}")
            pairs.append((base, overlay))

    def merge(pair):
        base, overlay = pair
        merged = out / f"{base.stem}-{overlay.stem}.dtb"
        run("fdtoverlay", "-i", base, "-o", merged, overlay)
        node = "/samsung_mobile_device"
        if run("fdtget", "-t", "s", merged, node + "/battery", "compatible")[0] != "samsung,sec-battery":
            raise ValueError(f"Unexpected battery binding in {merged.name}")
        children = run("fdtget", "-l", merged, node)[0].splitlines()
        if not {"max77705-charger", "max77705-fuelgauge"}.issubset(children):
            raise ValueError(f"Missing power nodes in {merged.name}")
        return merged.name

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for name in pool.map(merge, pairs):
            print("PASS", name, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--jobs", type=int, choices=range(1, 9), default=2)
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        check(args.source.resolve(), Path(temp), args.jobs)
