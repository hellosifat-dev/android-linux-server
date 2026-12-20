# Android Linux Server

Can a spare Android phone take work off a Linux server? This project documents how to evaluate that question without changing the phone's boot chain.

**Status · Research and design.** The repository contains compatibility notes and repository checks. No worker, controller or installer has shipped.

| Device | Evidence | Recommendation |
| --- | --- | --- |
| [Samsung p3q](devices/samsung-p3q/README.md) | Stock Android inspected over USB | Evaluate a non-root worker |
| [Xiaomi citrus](devices/xiaomi-citrus/README.md) | Pending | Collect separate evidence |

Start with [compatibility](docs/compatibility.md), then review the [architecture](docs/architecture.md) and [pilot prerequisites](docs/installation.md). For operational issues see [troubleshooting](docs/troubleshooting.md) and [recovery](docs/recovery.md).

Read the [public findings](reports/README.md), [contribution guide](CONTRIBUTING.md), [security policy](SECURITY.md) and [changelog](CHANGELOG.md).

Original project material is available under the [MIT License](LICENSE). External projects retain their own licenses.
