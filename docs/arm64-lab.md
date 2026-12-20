# Phase 11 · ARM64 build laboratory

Two independent tests run on an x86-64 Linux host. The Debian test uses its own distribution kernel and QEMU hardware. The Samsung build targets the US phone. Never attach a phone, pass through USB devices, supply a physical disk or use a production host for these tests.

## Disposable Debian 13 guest

The lab used Ubuntu 24.04 under WSL, Python 3.12 and Ubuntu packages qemu-system-arm, qemu-utils and qemu-efi-aarch64. The [launcher](../scripts/linux/boot_trixie.py) requires Python 3.11 or later. Run as an ordinary Linux user in a private local terminal.

1. Obtain debian-13-nocloud-arm64.qcow2 and SHA512SUMS from the [Debian cloud image directory](https://cloud.debian.org/images/cloud/trixie/latest/). Check the image against Debian's published digest. Keep the image under private/ or outside the repository.
2. Use the commands below from the project root. The launcher also checks the exact Phase 11 digest. The latest directory changes over time. A newer image needs independent verification and a reviewed digest update.
3. The serial console is local. The first-boot wizard may be obscured by AppArmor messages. Press Enter at its prompt, select UTC and set a fresh throwaway root password for this guest only. Log in as root on the serial console. Keep the session private. QEMU uses a temporary disk overlay, no host forwarding and restricted user networking. No shared folders or external block devices are attached.

~~~sh
python3 scripts/linux/boot_trixie.py --check-only private/debian-13-nocloud-arm64.qcow2
python3 scripts/linux/boot_trixie.py private/debian-13-nocloud-arm64.qcow2
~~~

At the guest console check the release, architecture, service state, interface and storage. Keep the output local. Verify that the architecture is arm64 and PID 1 is systemd. A login prompt alone does not establish service health.

~~~sh
cat /etc/debian_version
uname -mr
dpkg --print-architecture
cat /proc/1/comm
systemctl is-system-running --wait
systemctl --failed --no-legend
systemctl is-active ssh ssh.socket
ip -4 -o addr show scope global | wc -l
ip route show default | wc -l
findmnt -n -o FSTYPE /
systemd-detect-virt
systemd-run --wait --pipe --quiet /usr/bin/uname -m
~~~

Use `systemctl poweroff` **inside the disposable guest only** after testing. The guest disk changes are discarded. Do not publish raw console logs.

## US Samsung kernel

Use a separate disposable, unprivileged Linux build environment without network access or secrets. Review the [source revision](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/tree/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e) first. Its build script references a vendor LLVM 10 path. The saved defconfig identifies Android Clang 11. The experiment used Ubuntu LLVM 18.1.3, AArch64 GNU cross tools, GNU Make, bc, Flex, Bison, OpenSSL development headers, Python 3 and system DTC. Toolchain differences matter.

The following Bash examples start at the source root and assume fresh, writable sibling output directories. The system DTC is selected explicitly. No target installs anything.

~~~bash
export PATH="/usr/lib/llvm-18/bin:/usr/bin:/bin"
common=(ARCH=arm64 LLVM=1 LLVM_IAS=1 CROSS_COMPILE=aarch64-linux-gnu-
        CLANG_TRIPLE=aarch64-linux-gnu- DTC_EXT=/usr/bin/dtc CONFIG_BUILD_ARM64_DT_OVERLAY=y)
make O=../out "${common[@]}" vendor/p3q_usa_singlew_defconfig
make -j8 O=../out "${common[@]}" Image
~~~

Preserve that first result. For a separate Debian configuration experiment, keep the same source and use a second output directory. Inspect the resulting .config after dependency resolution. The overlay make variable alone does not establish the saved Kconfig value.

~~~bash
make O=../debcfg "${common[@]}" vendor/p3q_usa_singlew_defconfig
bash scripts/config --file ../debcfg/.config -e DEVTMPFS -e FHANDLE -e AUTOFS_FS -e TMPFS_XATTR -e TMPFS_POSIX_ACL
make O=../debcfg "${common[@]}" olddefconfig
make -j3 O=../debcfg "${common[@]}" CC=clang KCFLAGS=-Wno-error=strict-prototypes prepare init/main.o arch/arm64/kernel/head.o drivers/base/devtmpfs.o fs/fhandle.o
~~~

Direct Clang invocation skips the vendor warning gate. The experimental flags change diagnostic handling. Treat every remaining warning as unresolved. Do not use these outputs for deployment. See the [Phase 11 report](../reports/public/phase-11-virtual-boot.md) for results and limits.

### Reproduce the compiler compatibility experiment

Run only in the isolated build workspace after recording the baseline. The final command below combines the flags that let the individual objects compile. It preserves diagnostics as warnings for specific cases. Neither the source files nor the CFI and shadow-call-stack options are edited.

~~~bash
make -j8 -k O=../out "${common[@]}" CC=clang \
  KCFLAGS=-Wno-error=strict-prototypes \
  CFLAGS_sde/sde_hw_vdc.o=-Wno-error=implicit-int \
  CFLAGS_sde/sde_hw_dsc_1_2.o=-Wno-error=implicit-int \
  CFLAGS_src/vl53l5_k_module.o=-Wno-error=unused-but-set-variable Image
~~~

Check the exit code. Inspect a fresh output directory for vmlinux and arch/arm64/boot/Image. Do not count partial LLVM objects, a successful configuration step or a stale file as a linked kernel. Verify the ARM64 ELF architecture and kernel header separately before reporting a build. A raw Image is insufficient for device deployment.
