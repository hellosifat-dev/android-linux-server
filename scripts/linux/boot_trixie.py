"""Boot the pinned Debian guest in a disposable, restricted QEMU session."""
import argparse
import hashlib
import os
from pathlib import Path
import sys

SHA512 = (
    "84d576b31c5ff7e09995a35b753ebda2bb358ec3f010962024e103be1fb7a084"
    "47580adc68f71e1e3ada8ed2aedc520415c10943725c2184c42a109ec5cdd49a"
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--firmware", type=Path,
                        default=Path("/usr/share/qemu-efi-aarch64/QEMU_EFI.fd"))
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    image = args.image.resolve(strict=True)
    if not image.is_file() or not args.firmware.is_file():
        sys.exit("A regular image and ARM64 UEFI firmware are required")
    with image.open("rb") as stream:
        if hashlib.file_digest(stream, "sha512").hexdigest() != SHA512:
            sys.exit("Image differs from the Phase 11 snapshot")
    print("Phase 11 image checksum matched", flush=True)
    if args.check_only:
        return
    if os.geteuid() == 0:
        sys.exit("Run the guest as an unprivileged user")
    drive = "file=" + str(image).replace(",", ",,") + ",format=qcow2,if=virtio,snapshot=on"
    os.execvp("qemu-system-aarch64", [
        "qemu-system-aarch64", "-machine", "virt,accel=tcg", "-cpu", "cortex-a72",
        "-m", "2048", "-smp", "1", "-icount", "shift=1,sleep=on", "-bios", str(args.firmware),
        "-drive", drive, "-netdev", "user,id=n0,restrict=on",
        "-device", "virtio-net-pci,netdev=n0,romfile=",
        "-display", "none", "-monitor", "none", "-serial", "stdio", "-no-reboot",
    ])


if __name__ == "__main__":
    main()
