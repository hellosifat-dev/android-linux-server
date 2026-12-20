# Contributing

Use a topic branch based on current main. Keep one purpose per commit and use Conventional Commits such as `docs: clarify USB prerequisites`. Preserve existing author identity. Never rewrite shared history.

For each device, record model, codename, regional variant, software generation, evidence source and what remains untested. Distinguish a working Android feature from native Linux support. Cite upstream sources. Submit only manually summarized findings.

For each milestone update the README, relevant guides and CHANGELOG.md. Stage explicit paths. Run the following from the repository root with Git and PowerShell 7.

```powershell
git diff --cached --check
git diff --cached
pwsh -NoProfile -File tests/review.ps1
```

Review every changed line, including filenames, links and metadata. Check the [security policy](SECURITY.md) and document dependency licenses before committing. Repeat review before pushing, including every outgoing commit. Confirm the remote and branch, push normally and compare HEAD with the remote main reference. Resolve divergence by reviewing changes first.

For a pull request describe validation, limitations and recovery steps. Public issues must contain sanitized reproductions only.
