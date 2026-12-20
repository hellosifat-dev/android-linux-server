# Review the Git index, including unchanged tracked files.
$ErrorActionPreference = 'Stop'
Set-Location "$PSScriptRoot/.."
$files = @(git ls-files)
if ($LASTEXITCODE -or !$files.Count) { throw 'Empty or unreadable index' }
foreach ($path in 'private/raw.md','reports/raw.md','config/network.yaml','.env.production','id_ed25519','backup.pem','device.log','boot.img','guest.qcow2','vmlinux','board.dtbo','module.ko','test.elf','firmware.tar.md5') {
    git check-ignore -q -- $path
    if ($LASTEXITCODE) { throw "Missing exclusion for $path" }
}
$patterns = @(
    '-{5}BEGIN [A-Z ]*PRIVATE KEY', 'github_pat_\w{20,}|gh[pousr]_\w{20,}|AKIA[A-Z0-9]{16}',
    '(password|token|secret|api[_-]?key)\s*[:=]\s*\S+',
    '\b\d{14,32}\b', '(?:[a-f0-9]{2}[:-]){5}[a-f0-9]{2}',
    '\b(?:\d{1,3}\.){3}\d{1,3}\b', '(imei|eid|serial(number|no)?|ssid)\s*[:=]\s*\S+',
    '[\w.+-]+@[\w.-]+\.[a-z]{2,}', 'https?://[^/\s]+@', '[A-Z]:\\Users\\'
)
foreach ($file in $files) {
    if ($file -notmatch '(^LICENSE$|^\.git(ignore|attributes)$|\.md$|^tests/review\.ps1$|^tests/p3q_dt\.py$|^scripts/linux/boot_trixie\.py$)') {
        throw "Review file type and licensing before extending policy for $file"
    }
    $body = (git show ":$file") -join [Environment]::NewLine
    if ($LASTEXITCODE -or !$body) { throw "Cannot read $file" }
    foreach ($pattern in $patterns) {
        if ($body -match $pattern) { throw "Possible private data in $file" }
    }
    if ($file -notlike '*.md') { continue }
    foreach ($link in [regex]::Matches($body,'\]\(([^)#]+)')) {
        $target = $link.Groups[1].Value
        if ($target -match '^https://') { continue }
        $base = Split-Path (Join-Path $PWD $file)
        $relative = [IO.Path]::GetRelativePath($PWD.Path,(Join-Path $base $target)).Replace('\','/')
        if ($files -cnotcontains $relative) { throw "Broken link in $file to $target" }
    }
}
Write-Output "Reviewed $($files.Count) indexed files, ignore rules and local links. Manual review still required."
