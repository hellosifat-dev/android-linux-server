# Compatibility

| Environment | Samsung SM-G998U binary 5 |
| --- | --- |
| Stock Android | USB debugging and basic hardware telemetry observed |
| Direct Termux | Candidate for an isolated trial |
| Debian ARM64 in [PRoot](https://github.com/termux/proot-distro) | Optional for glibc applications. Shares the Android kernel and permissions. |
| Rooted Android | Excluded. No supported route verified. |
| Native postmarketOS, Ubuntu Touch, Droidian or Mobian | No validated device image found |
| Native Debian or Alpine ARM64 | Generic userspace available. Board boot path unverified. |

Read the [inspection summary](../reports/public/samsung-p3q.md). Carrier access and bootloader authorization are independent. Never apply Exynos SM-G998B images to p3q.

Before claiming a native port, require repeatable cold boot, CPU scaling, RAM stability, safe storage mounts, USB role switching, Wi-Fi reconnect, Ethernet testing, charging, battery telemetry, thermal protection and unattended SSH recovery. Record each result independently. Chipset support alone cannot establish these properties.

[Phase 9 source review](../reports/public/phase-9-native-linux.md) covers the US kernel configuration, board overlays and evidence required to reopen native installation.

[Phase 10 offline tests](../reports/public/phase-10-arm64.md) confirm structural overlay merges for CVCG. The stock configuration lacks devtmpfs and file handles required by systemd 257.

[Phase 11](../reports/public/phase-11-virtual-boot.md) confirms Debian 13.8 boots on QEMU virt with Debian's kernel. This test does not establish SM-G998U boot compatibility.
