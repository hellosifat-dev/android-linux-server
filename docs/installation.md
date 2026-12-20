# Inspection and pilot plan

There is no installer or runnable service yet. Repository checks require Git and PowerShell 7 only. Follow [Contributing](../CONTRIBUTING.md) to run them.

For an isolated Debian guest or a kernel cross-build, see the [ARM64 lab guide](arm64-lab.md). Neither test requires a USB device.

## Read-only inspection

Use trusted [Android SDK Platform Tools](https://developer.android.com/tools/releases/platform-tools) on a computer authorized by the device owner. Attach one USB device. Keep all terminal output local. The device list includes identifiers.

```sh
adb version
adb devices -l
adb -d shell getprop ro.product.model
adb -d shell getprop ro.product.device
adb -d shell getprop ro.boot.flash.locked
adb -d shell getprop ro.boot.vbmeta.device_state
adb -d shell getprop ro.boot.verifiedbootstate
```

Stop for ambiguous targets or missing authorization. Empty values mean unknown.

## Proposed pilot

1. Check backups, patch status and network isolation. Prefer restricted Wi-Fi with outbound HTTPS. Test USB tethering routes or powered Ethernet separately.
2. Inventory any existing [Termux](https://github.com/termux/termux-app) installation. Preserve app data and use compatible package sources. Choose Python or Node.js. Use optional OpenSSH with keys on a restricted management network only.
3. After implementation, compare one synthetic job with a Debian reference. Begin with one thread, a 512 MiB working-set target and 1 GiB scratch budget.
4. Test duplicate delivery, termination, lost networking and restart after first unlock. Require one durable result per job and successful fallback.
5. Run supervised screen-off trials for 24 hours then 72 hours. Stop on abnormal heat, charging instability or lost work. Confirm measured throughput benefits before expanding.
