# Phase 10 · Offline ARM64 porting research

**SM-G998U · 21 December 2026 · Source study only**

All **21** combinations declared by the US board Makefile merged successfully with upstream device-tree tools. Each result contained the Samsung battery binding and MAX77705 charger and fuel-gauge nodes. The source configuration lacks two systemd prerequisites. **No kernel or Debian system was booted.** The [Phase 9 boot authorization decision](phase-9-native-linux.md) remains unchanged.

## Source and trust boundary

This study used selected text files from the [CVCG community import](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/tree/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e), Linux 5.4.86, Android 12, US singlew. The previously observed phone build was BULJ. Compare findings against the matching vendor release before drawing hardware conclusions.

Source retrieval and documentation checks used the network. Compilation, overlay application and inspection ran locally in Ubuntu 24.04 on WSL x86-64. No phone commands, server changes, third-party build scripts or firmware downloads were involved. Git blob IDs matched the pinned repository for the seven overlays, board Makefile, defconfig and 27 top-level Qualcomm DTS/DTSI files. This checks content identity against the mirror only. The local subset resolved the msm_ion_ids.h link using its UAPI target.

## Device-tree experiment

The [board rules](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/blob/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e/arch/arm64/boot/dts/samsung/palette/p3q/Makefile) associate every row with lahaina, lahaina-v2 and lahaina-v2.1. The revision columns below are decimal values read from the compiled overlay properties dtbo-hw_rev and dtbo-hw_rev_end. No active phone revision was inferred.

| Overlay | Revision fields | Standalone warnings | Bases passing |
| --- | --- | ---: | ---: |
| r02 | 2–2 | 823 | 3/3 |
| r03 | 3–4 | 835 | 3/3 |
| r05 | 5–6 | 834 | 3/3 |
| r07 | 7–8 | 834 | 3/3 |
| r09 | 9–10 | 834 | 3/3 |
| r11 | 11–15 | 834 | 3/3 |
| r16 | 16–32 | 834 | 3/3 |

The three bases emitted 373, 374 and 374 warnings respectively with DTC 1.7.0. For example, r11 emitted 281 unit-address versus reg warnings, 197 GPIO property warnings and 54 reg-format warnings. Some fragments lack parent bus context during standalone checks. Inspect each merged bus and binding before judging impact. No warnings were fixed or waived as safe. A merge checks resolvable structure only. It cannot verify wiring, driver probe, charging safety or thermal limits.

### Reproduce without a phone

Use a trusted local copy of the pinned kernel tree with symlinks preserved, outside this checkout or under ignored private/. Keep firmware and diagnostic files separate. From the project root, with Python 3.12, GNU cpp, dtc, fdtget and fdtoverlay already available, run the [offline test](../../tests/p3q_dt.py).

~~~sh
python3 tests/p3q_dt.py /path/to/kernel-source --jobs 2
~~~

The test expects the kernel root containing arch and include. It reads the CVCG defconfig, checks the pairing rules, preprocesses the three bases, compiles them with symbols, compiles the seven overlays, checks both revision fields, merges each pair and queries power nodes. It exits on tool or assertion failures. Temporary binaries are discarded. Expect 21 PASS lines. Warning counts may vary by compiler. The script checks inputs relevant to this study and does not authenticate a source checkout.

## Debian 13 readiness

Compared the [singlew defconfig](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/blob/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e/arch/arm64/configs/vendor/p3q_usa_singlew_defconfig) with the [systemd 257 requirements](https://github.com/systemd/systemd/blob/v257/README). These are source settings. Kconfig resolution and the running device can differ.

| Area | Evidence and offline engineering decision |
| --- | --- |
| Device nodes and file handles | DEVTMPFS and FHANDLE are explicitly off. In a separate experimental configuration request both built in. Recheck the resulting .config and test device discovery and mounts before expecting systemd to function. |
| Core userspace | CGROUPS, INOTIFY_USER, SIGNALFD, TIMERFD, EPOLL, UNIX, SYSFS and PROC_FS are built in. AUTOFS_FS, TMPFS_XATTR and TMPFS_POSIX_ACL are off. Review these recommended options separately. |
| Early boot | ARM64 uses 4 KiB pages. BLK_DEV_INITRD, gzip and LZ4 readers are enabled. INITRAMFS_SOURCE is empty. A standalone Linux initramfs would need its own init, device setup, firmware policy and console. VT is off. GENI serial console support supplies no evidence of an accessible UART. |
| Storage | Qualcomm UFS, SCSI disk, ext4 and F2FS are built in. Android encryption, device mapper and dynamic partition metadata remain separate concerns. Do not assume any existing volume can serve as Debian root. |
| Android integration | Binder, ashmem and vendor hooks exist. Trace their consumers before removing features. Replace Android init and ueventd responsibilities for permissions, modules and firmware. The firmware user-helper fallback is enabled, while systemd expects kernel-side loading. Inventory required files and licensing first. |
| Wi-Fi | BCM4389 is modular, with Broadcom DHD PCIe and configured firmware and NVRAM paths. MODVERSIONS is enabled. Match module ABI, board calibration and firmware provenance. Generic WLAN support cannot establish connectivity. |
| Headless network | USB dual role, configfs NCM gadget and RTL8152 host driver are enabled. Standard configfs ECM and RNDIS options are off. A gadget needs userspace setup and a host peer. A USB Ethernet adapter needs host mode and a separately verified power path. Neither was exercised. |
| Power | MAX77705 charger and fuel gauge support, Samsung battery support and thermal governors are present. Audit vendor services, regulator sequencing and emergency shutdown independently before sustained operation. |

## Build and validation boundary

AArch64 GCC 13.3 cross-compiled a small static Linux userspace probe. File inspection identified a 64-bit little-endian AArch64 ELF. QEMU was unavailable in the inspected WSL environment. No program execution, Debian VM boot, full kernel build, module build or boot image creation occurred.

For a future isolated build, verify the matching source release, toolchain requirements and generated configuration first. Preserve a baseline and compare a separate Debian configuration with the kernel configuration diff tool. Build the kernel and matching modules in a disposable Linux environment. A generic ARM64 VM can validate a Linux userspace and service startup with a compatible virtual kernel. It cannot validate Qualcomm peripherals, Samsung boot policy or the phone's power behavior.

## Licensing

The [kernel notice](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/blob/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e/COPYING) specifies GPL-2.0 with the Linux syscall exception and allows file-specific terms. Python uses the PSF license, GNU CPP and GCC are GPL tools, and the inspected device-tree-compiler package lists GPL-2+ with component-specific terms. These are external tools. Only original test code and documentation are published here. No third-party sources, compiled blobs, calibration files or executables are redistributed.
