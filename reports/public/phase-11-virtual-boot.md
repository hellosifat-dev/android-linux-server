# Phase 11 · Debian virtual boot and Samsung kernel build

**21 December 2026 · local WSL laboratory**

Debian 13.8 reached multi-user mode on an emulated ARM64 machine using its own distribution kernel. The Samsung experiment used a different kernel and a different hardware target. The [locked SM-G998U binary 5 decision](phase-9-native-linux.md) remains unchanged. No commands targeted a phone or the existing Debian server.

## Debian guest observations

| Test | Result |
| --- | --- |
| Host and emulator | Ubuntu 24.04 on WSL x86-64, QEMU 8.2.2, TCG, ARM64 UEFI |
| Successful guest | virt machine, one Cortex-A72, 2 GiB memory, instruction-count clock, temporary virtio disk |
| Release and kernel | Debian 13.8, Linux 6.12.122+deb13-arm64, aarch64, dpkg arm64 |
| Boot and storage | Serial login succeeded, root ext4, EFI mounted, QEMU virtualization detected |
| Service manager | PID 1 systemd 257.13, state running, multi-user target active, zero failed units |
| Job smoke test | A transient systemd service ran uname -m and returned aarch64 with exit status zero |
| Networking | One global-scope IPv4 address and zero default routes observed. A Python TCP client and listener exchanged a test payload on loopback. No LAN or internet test. |
| SSH | Both OpenSSH packages absent. Service and socket inactive. No SSH login or exposed port. |
| Shutdown | Orderly poweroff observed and original image digest rechecked |

The first three-vCPU run timed out waiting for the EFI device and entered emergency mode. A one-vCPU retry mounted EFI but stalled during serial wizard interaction. Both temporary sessions were stopped. The successful run used the [Python launcher](../../scripts/linux/boot_trixie.py) with a single virtual CPU and instruction counting. The wizard required a local timezone selection and temporary credentials. No single root cause was isolated.

The [official Debian NoCloud image](https://cloud.debian.org/images/cloud/trixie/latest/) matched the published SHA-512 manifest fetched over HTTPS. The launcher pins that digest and rejected a different test input. The latest directory is mutable. No independent signature validation was performed. Restricted QEMU user networking and no port forwarding kept the guest separate from the home server.

## Kernel source and configuration

The [CVCG source commit](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/commit/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e) is for Android 12 SM-G998U binary 5. Reconstructing the Git tree from the unpacked source produced the same tree ID as the remote commit. This establishes identity with the community mirror. Exact BULJ equivalence remains unverified.

Builds ran unprivileged in a separate network namespace. The generated US configuration identified Linux 5.4.86-qgki. The vendor secgetspf utility was unavailable, so the optional SEP version lookup did not supply a value. System DTC replaced the bundled tool. The [offline overlay test](../../tests/p3q_dt.py) passed all 21 pairs against the full source, subject to the [Phase 10 warnings](phase-10-arm64.md).

| Build experiment | Evidence |
| --- | --- |
| Baseline with LLVM 18 | Configuration generated. The vendor compiler wrapper rejected unused-variable warnings in sec_debug.h, legacy_freezer.c and page-writeback.c. |
| Direct Clang | A strict-prototype diagnostic stopped security/sdp/dd_core.c. |
| Strict prototype treated as warning | Two implicit return types in display code and unused variables in the VL53L5 sensor driver still halted compilation. |
| Separate Debian configuration | Kconfig retained FHANDLE, DEVTMPFS, AUTOFS_FS, TMPFS_XATTR and TMPFS_POSIX_ACL. ARM64 head.o compiled as a relocatable ELF. init/main.o, devtmpfs.o and fhandle.o compiled as LLVM bitcode with LTO enabled. This configuration was tested at object level only. |

See the [reproduction guide](../../docs/arm64-lab.md) for the baseline and diagnostic flags. No kernel source changes were needed for the object tests. The relaxed diagnostic policy requires review before any deployment. No external modules, device boot image or firmware are distributed.

## Final result for the US vendor configuration

**The incremental Image build exited successfully.** The final retry kept the strict-prototype warning visible and treated implicit return types in two display objects and unused variables in one sensor object as warnings. The source remained unchanged. LTO, Clang CFI, shadow call stack and SELinux remained enabled in the resolved configuration. The vendor build-time integrity procedure completed before objcopy.

- vmlinux was identified as ELF64 AArch64.
- The raw Image was 48,292,352 bytes. File inspection identified little-endian ARM64 with 4 KiB pages. The ARM64 magic at offset 56 and embedded Linux version 5.4.86-qgki matched expectations.
- The image used the vendor configuration with FHANDLE and DEVTMPFS off. The separate five-option experiment produced individual objects only.
- The log included missing external Android perflog header paths, static export warnings, Python syntax warnings and the compiler diagnostics described above. A clean repeat build with the original vendor toolchain remains unverified.

This establishes cross-compilation only. The output is neither a Samsung installation package nor a tested Debian kernel. It was never run on the phone or in the Debian VM. There was no hardware validation, matching BULJ source verification, module installation, bootloader change or flashing.

## Licensing and publication

The source mirror's [kernel terms](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/blob/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e/COPYING) and per-file notices remain applicable. QEMU, Ubuntu's EDK II firmware, Debian, LLVM, DTC and Python remain external under their respective licenses. The project publishes its original launcher and documentation only. Source archives, VM disks, raw logs, credentials and kernel binaries are excluded.
