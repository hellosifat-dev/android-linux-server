# Samsung Galaxy S21 Ultra feasibility assessment

**Decision · 2026-12-21** — Keep stock Android on the US SM-G998U binary 5. A non-root pilot is plausible. Native deployment and unattended service remain unverified.

## Observed over authorized USB

- p3q, Qualcomm SM8350, ARM64, eight online CPUs, Android 12 and Linux 5.4.
- Flash lock asserted, vbmeta locked, Verified Boot green and reported warranty bit zero.
- OEM unlock permission off. The support property was empty. Developer menu availability was not inspected.
- Android reported mounted data storage, Wi-Fi connectivity records, USB host capability, charging and thermal telemetry.

The security patch was from 2022. Treat the device as untrusted pending remediation. Avoid sensitive workloads. No boot changes, native boot, Ethernet, SSH, load or endurance tests occurred.

## Interpretation

The [community compatibility record](https://github.com/afaneh92/USACanadaSamsungBootloaderUnlock/blob/main/README.md) lists G998U bootloader V1. It provides no basis for expecting V5 support. No supported owner unlock path was verified. [Samsung rollback protection](https://docs.samsungknox.com/admin/fundamentals/whitepaper/samsung-knox-mobile-security/assets/Knox-security-white-paper-r1.pdf) makes a downgrade unsuitable.

The [community recovery documentation](https://github.com/afaneh92/android_device_samsung_p3q) lists p3q. See the [Phase 9 source audit](phase-9-native-linux.md) for repository contents and US kernel findings. No matching board target appeared in the inspected [upstream Qualcomm build list](https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/qcom/Makefile). Reassess only with exact-model evidence.
