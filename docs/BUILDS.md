<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# The two builds, and where every file comes from

Every LibreVentoy release contains two builds of the same Ventoy version.

- **libre**: only files I built from source in CI, twice, in two different
  folders, with the two results byte for byte the same.
- **checked**: the libre build plus a few files that only their makers can
  produce. The builder downloads each one from its maker while it builds,
  checks it, and only then puts it in. None of them is ever committed to this
  repository.

One `SHA256SUMS`, signed with my key on my own computer, covers both.

## The four kinds of file

Every binary is listed in [`tools/build/blob-sources.tsv`](../tools/build/blob-sources.tsv)
with its full SHA-256 and one of these labels.

| Label | Meaning | In libre | In checked |
|---|---|---|---|
| `built` | source and recipe are here, and I build it | yes | yes |
| `replaced` | upstream shipped someone else's binary; I build my own from signed source and ship that | yes | yes |
| `verified` | free software that only works with its maker's signature, so a rebuild would be useless | no | yes, after the checks below |
| `dropped` | closed source, or impossible to trace to source | no | only where the maker's file can be checked, as below |

## How a maker's file is checked

For every file the checked build fetches:

1. It comes from the maker's own download, never a mirror the maker doesn't name.
2. Its full 64-character SHA-256 must match the maker's published hash. A short
   hash is never accepted.
3. Its signature must check out against a pinned key: GPG where the maker signs
   with GPG, Authenticode for Windows files, the UEFI signature for boot files.
   Both checks where both exist.
4. Where a maker publishes no signature at all, the hash alone is used, and the
   manifest says so beside that file.
5. If any check fails, the build fails. Nothing is ever shipped on a "warning".

You can run the same checks yourself:

```bash
ventoy-verify sources            # checks every maker file against the lock
ventoy-verify blob path/to/file  # says whether a file is built, checked or unknown
```

## Files that differ between the builds

| File | libre | checked | What it's for |
|---|---|---|---|
| Rocky Linux shim and MokManager (64-bit) | yes, once rebuilt from Rocky's source to the same bytes | yes, from Rocky's signed package | Secure Boot on 64-bit machines |
| 32-bit Secure Boot files | no | only if a signed 32-bit shim with public source is available | Secure Boot on 32-bit UEFI machines |
| ImDisk driver | no | yes, from its author, Authenticode checked | mounting ISOs inside Windows setup |
| Windows Boot Manager and its boot configuration | no | taken from the ISO you're booting, never shipped | WinPE ISOs through wimboot on BIOS machines |
| Kerio Control module | no, until rebuilt from source | no, until rebuilt from source | booting Kerio Control ISOs |

Everything else is identical in both.

## No proprietary file is ever committed

A check runs on every merge from upstream. If upstream adds or changes a binary
that isn't already built here or checked against its maker, the merge stops,
nothing is pushed, and an issue opens with the file's path and hash. The blob
gets a recipe or a maker check first, then the merge goes in.

Upstream's own git history still contains the files they committed in the
past. That history has to stay intact for this fork to stay level with
Ventoy. What I ship, and the files at the tip of `main`, are clean.

## One branch per replacement

Each file I had to replace has a branch, `blob/<name>`, with its recipe, its
pinned sources and the hash the build should produce. Each branch builds twice
in CI and publishes the output with a signed `SHA256SUMS`, so anyone can
download it, rebuild it and compare before it reaches `main`.
