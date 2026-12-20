# Android Linux Server

Can a phone cold-boot Linux and serve as an ARM64 worker? [Phase 9](reports/public/phase-9-native-linux.md) found US kernel sources for a related Samsung build. An authorized native boot path on SM-G998U binary 5 remains unverified.

**[Phase 11 · Virtual boot and kernel build](reports/public/phase-11-virtual-boot.md)** — Debian 13.8 reached multi-user mode on QEMU ARM64. The separate US p3q build produced a raw ARM64 kernel Image. Hardware boot remains unverified. See the [lab guide](docs/arm64-lab.md).

**[Phase 10 · Offline ARM64 research](reports/public/phase-10-arm64.md)** — All 21 US device-tree combinations merged with power nodes present. The CVCG configuration lacks two systemd prerequisites. No hardware boot was attempted. The repository contains compatibility notes and repository checks. No worker, controller or installer has shipped.

| Device | Evidence | Recommendation |
| --- | --- | --- |
| [Samsung p3q](devices/samsung-p3q/README.md) | Stock Android inspected over USB | Preserve Android pending native boot evidence |
| [Xiaomi citrus](devices/xiaomi-citrus/README.md) | Pending | Collect separate evidence |

Start with [compatibility](docs/compatibility.md), then review the [architecture](docs/architecture.md) and [pilot prerequisites](docs/installation.md). For operational issues see [troubleshooting](docs/troubleshooting.md) and [recovery](docs/recovery.md).

Read the [public findings](reports/README.md), [contribution guide](CONTRIBUTING.md), [security policy](SECURITY.md) and [changelog](CHANGELOG.md).

Original project material is available under the [MIT License](LICENSE). External projects retain their own licenses.
