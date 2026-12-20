# Troubleshooting

| Symptom | First check |
| --- | --- |
| ADB missing | Locate the SDK platform-tools directory and invoke adb by full path. |
| No USB target | Check data cable, port and signed interface driver. |
| Unauthorized | The owner must review the debugging prompt on the unlocked phone. |
| Multiple targets | Disconnect unrelated devices before continuing. |
| Empty boot property | Record unknown and compare independent lock signals. |
| Worker disappears when idle | Check Android process limits, [Doze](https://developer.android.com/training/monitoring-device-state/doze-standby) and first unlock. Reassign expired work. |
| Native extension fails | Check ARM64 ABI and Bionic versus glibc. |
| Charging falls behind | Pause jobs and review charger, hub and battery condition. |

For persistent failures follow the [recovery plan](recovery.md).
