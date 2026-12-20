# Security policy

This research project has no production release. Never expose an unpatched phone, debugging endpoint, Redis instance or worker control port to the internet.

Use GitHub's private vulnerability reporting option in the Security tab when available. If unavailable, request a private channel from the maintainer without sharing details publicly. Include affected revisions and a minimal synthetic reproduction.

Keep raw data under the ignored private/ directory or outside the checkout. Never submit device identifiers, screenshots, account details, network addresses, logs, credentials, key material, firmware or private configurations. Write summaries from an allowlist of technical findings. Review Git history as well as the final tree.

If a secret leaks, revoke or rotate it immediately, restrict access and privately notify the maintainer. Deleting a file in a later commit leaves previous versions accessible. Coordinate remediation before rewriting any history.
