# Phase 9 · Native Linux on the US Galaxy S21 Ultra

**21 December 2026 · SM-G998U · p3q · G998USQU5BULJ · binary 5**

**Decision — preserve Android.** No documented, authorized way to start a replacement OS on this locked build was verified. A US-specific kernel source tree makes offline port research practical. It does not establish that the bootloader will accept the result. No repeatable native Linux boot on this exact variant and revision was found.

Success means a cold boot into a Linux init process and ARM64 root filesystem without Android userspace, followed by remote administration. Samsung boot firmware and peripheral firmware may still be necessary. A vendor-derived Linux kernel could meet this goal. Termux, PRoot, chroot, an Android GSI and a recovery shell do not demonstrate it.

## 1. What was checked on the phone

A read-only USB ADB recheck returned SM-G998U, G998USQU5BULJ, flash lock 1, verified state green and vbmeta locked. [Samsung's update history](https://doc.samsungmobile.com/SM-G998U/016683210121/eng.html) lists BULJ. The [earlier inspection](samsung-p3q.md) recorded OEM unlock permission off and an empty support property. Neither establishes the presence of a working unlock control.

The partition directory included boot, vendor_boot, dtbo, vbmeta, recovery and super. Only names were read. These names cannot establish image formats, slot layout, trust policy or a safe destination for Linux. Android denied reads of the live device-tree model and compatible properties. The active board overlay remains unknown.

No Download Mode visit, reboot, partition dump, boot trial, firmware download or configuration change occurred. No third-party build scripts were executed.

## 2. Which authorized routes remain?

| Candidate | Evidence and decision |
| --- | --- |
| Samsung-supported unlock | No official procedure covering SM-G998U V5 was located. [AOSP unlock documentation](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking) describes an implementation contract. It cannot certify Samsung support. An unlock can erase user data. |
| Vendor-authorized Linux image | No Samsung-approved Linux boot image or documented owner key enrollment for this build was found. A locked device requires an accepted trust chain under [Android device-state rules](https://source.android.com/docs/security/features/verifiedboot/device-state). |
| Historical North American service | The [model table](https://github.com/afaneh92/USACanadaSamsungBootloaderUnlock/blob/db41f0107e466bc3678f65bdb0392a260ea5292d/README.md) explicitly lists G998U, U1 and W at V1. Its broad date guidance does not extend that entry to V5. This is a community claim, with no endorsement or independent service test. |
| Earlier software or another region | [Knox rollback protection](https://docs.samsungknox.com/admin/fundamentals/whitepaper/samsung-knox-mobile-security/system-security/hw-backed-security/) enforces minimum approved versions. Actual fuse counters were not read. Treat V1 rollback as unavailable. SIM release and changing carrier software confer no documented authority to boot Linux. |
| Recovery or alternate loader | A replacement recovery, UEFI loader or intermediate kernel would itself need an authorized entry path. No such path was demonstrated. A PC Fastboot client, ADB authorization and Samsung Download Mode cannot establish it. |

This assessment concerns documented authorization and compatibility. It makes no jurisdiction-specific legal determination. No bypass, commercial unlock service or cross-flash is recommended.

## 3. The strongest source lead

The [US Android 12 import](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/commit/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e) identifies **G998USQU5CVCG** from a Samsung SM-G998U source archive. Its [Makefile](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/blob/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e/Makefile) reports 5.4.86, matching the major, minor and patch version on BULJ. This is a community mirror of a different build. The version match does not prove identical source, module ABI, signing or compatibility. The [Samsung source portal](https://opensource.samsung.com/) returned HTTP 403 to the model query. An exact BULJ archive was not authenticated.

The [US board build rules](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/blob/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e/arch/arm64/boot/dts/samsung/palette/p3q/Makefile) pair seven p3q_usa_singlew overlays (02, 03, 05, 07, 09, 11, 16) with Lahaina base trees. These revision numbers are independent of bootloader binary 5. Selecting overlay 05 from the bootloader number would be unjustified.

| Static evidence in the [US configuration](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/blob/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e/arch/arm64/configs/vendor/p3q_usa_singlew_defconfig) | Still required on hardware |
| --- | --- |
| ARCH_LAHAINA, BLK_DEV_INITRD and MODULES enabled | Accepted kernel handoff, matching modules, CPU scaling, memory reservations and a working initramfs |
| SCSI_UFS_QCOM, EXT4_FS and F2FS_FS enabled | Stable UFS access, safe root mount and a separate plan for encrypted Android data |
| USB_DWC3 and USB_RTL8152 enabled | Host role, adapter enumeration, link recovery and concurrent charging |
| WLAN enabled | Actual radio driver, calibration, firmware, association and reconnect |
| THERMAL enabled and a battery node in the [revision 11 example](https://github.com/sac23/sac23-android_kernel_samsung_A12_p3q/blob/f3e1be1ab716e2be6208cea3ead9d2e81b68f86e/arch/arm64/boot/dts/samsung/palette/p3q/p3q_usa_singlew_w00_r11.dts) | Sensor accuracy, charger limits, throttling and protective shutdown without Android services |

This is a source configuration review. No kernel was compiled or booted. The running kernel configuration may differ.

### Similar projects that can mislead

- The [U1 import](https://github.com/sac23/android_kernel_samsung_p3q/commit/65762c2b5db136d354c1702e245350ee62310bca) targets G998U1UEU5CVGB and uses openw. [Skyward-Galaxy](https://github.com/yanzihan/Skyward-Galaxy/tree/72aa681a0a6211a85815c01cf17a2ab7cc25fb2d) lists SM-G9980 for p3q. Its [kernel directory](https://github.com/yanzihan/android_kernel_samsung_sm8350-p3q/tree/fffbecbe35958f25c015dfbf43a06e70c6ea3787/arch/arm64/boot/dts/samsung/palette/p3q) contains chn_hkx variants. Exynos SM-G998B is a different SoC family.
- **Correction to the earlier assessment.** The [p3q TWRP repository snapshot](https://github.com/afaneh92/android_device_samsung_p3q/tree/7a8c092b3c8d4a4bb24a3707e9ea1bbcaa642ff2) contains a README and documentation assets. The inspected revision does not provide a buildable recovery source tree. Its model list cannot establish V5 compatibility.

## 4. Mainline and distribution checks

The pinned upstream [SM8350 description](https://github.com/torvalds/linux/blob/87b69755cfd30f028f8f8822a7f1ea88036f7d88/arch/arm64/boot/dts/qcom/sm8350.dtsi) contains CPU, UFS, USB and thermal nodes. The [Qualcomm Makefile](https://github.com/torvalds/linux/blob/87b69755cfd30f028f8f8822a7f1ea88036f7d88/arch/arm64/boot/dts/qcom/Makefile) lists HDK, MTP, Surface Duo 2 and Sony PDX214/215 for SM8350. No p3q target appeared. A Samsung downstream overlay depends on its matching base and drivers. Applying it to an unrelated upstream board is unsupported.

No match surfaced for p3q or G998U in the inspected [Droidian manifest](https://github.com/droidian-images/droidian/blob/b1fe26b4da12227094a19b7665b63cfa5e7dd2c0/devices.yml) or [Ubuntu Touch catalog](https://devices.ubuntu-touch.io/). Automated access to [postmarketOS](https://wiki.postmarketos.org/wiki/Devices) and [Mobian](https://wiki.debian.org/Mobian/Devices) was challenged. No verified port surfaced in available searches. Private and unindexed efforts remain possible.

[Debian arm64](https://www.debian.org/releases/trixie/arm64/ch02s01.en.html) and [Alpine aarch64](https://alpinelinux.org/downloads/) can supply userspace. Neither generic root filesystem resolves the [ARM64 kernel handoff](https://docs.kernel.org/arch/arm64/booting.html), board setup or trust decision. Headless operation removes the display requirement but still needs trustworthy power management, networking and recovery.

## 5. Conditions for reopening installation

1. Obtain Samsung documentation covering the precise US model and binary, or a vendor-approved image with verifiable provenance. Stop here while this evidence is absent.
2. For independent offline research, request the matching BULJ source through Samsung Open Source. Compare board definitions, kernel configuration, modules and upstream dependencies. Keep external source and firmware under their own licenses.
3. Require evidence of a recoverable, authorized test path, exact board identification, independently verified backups and explicit owner approval before any device-state change.
4. Require a repeatable cold boot into Linux init, read-only storage identification, safe charging and thermal behavior, network reconnect and authenticated SSH after power loss. Validate on matching hardware before considering Android removal.

**Current outcome:** no approved installation plan. Preserve the working system. Erasing Android cannot satisfy the bootloader's trust requirements.
