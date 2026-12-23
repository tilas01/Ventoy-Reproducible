<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copy this into each release. Replace everything in CAPITALS.
     Releases are immutable: fill this in while the release is still a draft,
     with every asset and SHA256SUMS.asc already uploaded. See docs/RELEASING.md. -->

# LibreVentoy VERSION (Ventoy UPSTREAM_VERSION)

Built from upstream Ventoy `UPSTREAM_COMMIT`, released DATE.

## Which file do I want?

| You want | Download |
|---|---|
| Only free software on your stick | `libreventoy-VERSION-libre-linux.tar.gz` or `-windows.zip` |
| Everything upstream Ventoy can do | `libreventoy-VERSION-checked-linux.tar.gz` or `-windows.zip` |

Not sure? Take **checked**.

## Check it before you use it

```bash
gpg --verify SHA256SUMS.asc SHA256SUMS
sha256sum -c --ignore-missing SHA256SUMS
```

Signed with `2F7D B931 4196 855C A494  57E5 27C0 C250 44CC EC81`. Or, stricter:

```bash
ventoy-verify release --root . --key libreventoy-signing-key.asc
```

## What's new

- CHANGES FROM UPSTREAM, ONE LINE EACH
- CHANGES OF MY OWN, ONE LINE EACH

## Files in this release

| | Count |
|---|---|
| Built here, twice, same bytes | N |
| Replaced with my own build | N |
| Checked against their maker (checked build only) | N |
| Left out of the libre build | N |

The full list, with every hash, is in `manifest.json`.

## What the libre build can't do in this release

- LIST FROM THE README, WITH ANY CHANGES SINCE THE LAST RELEASE

## Maker files in the checked build

| File | Maker | Hash checked | Signature checked |
|---|---|---|---|
| FILE | MAKER | yes | GPG / Authenticode / UEFI / none published |

## This release can't change

Releases here are immutable. If you see a file in this release that isn't in
`SHA256SUMS`, or a signature that doesn't verify, don't use it, and please open
an issue.

## Known problems

- NONE, OR ONE LINE EACH
