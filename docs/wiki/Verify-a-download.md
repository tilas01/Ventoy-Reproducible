# Checking a download

Download your file, plus `SHA256SUMS` and `SHA256SUMS.asc` from the same
release.

## With gpg and sha256sum

```bash
gpg --import libreventoy-signing-key.asc
gpg --verify SHA256SUMS.asc SHA256SUMS
sha256sum -c --ignore-missing SHA256SUMS
```

Make sure gpg names this fingerprint:

```
2F7D B931 4196 855C A494  57E5 27C0 C250 44CC EC81
```

and compare it with the one on my GitHub profile. If either step fails, don't
use the file.

## With ventoy-verify

```bash
ventoy-verify release --root . --key libreventoy-signing-key.asc
```

This is stricter than gpg: it accepts only the one key you give it, checks the
signature before reading anything else, and tells you for every file whether I
built it or checked it against its maker.

## On Windows

```powershell
Get-FileHash .\libreventoy-VERSION-checked-windows.zip -Algorithm SHA256
```

Compare the result with the line for that file in `SHA256SUMS`, all 64
characters. To check the signature on Windows, use Gpg4win, or
`ventoy-verify.exe`.
