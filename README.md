<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

<!-- The banner is SVG rather than a committed PNG, for the reason the whole
     project exists: a picture nobody can read is a binary blob with a nicer
     file extension. `assets/banner.svg` is text, every mark in it is a line you
     can read, and editing it produces a diff rather than an opaque new file. -->
![Ventoy-Reproducible: every binary compiled in public](assets/banner.svg)

# Ventoy-Reproducible

**Trust is not verification, and Ventoy still asks for trust 201 times.**

### → [tilas01.github.io/Ventoy-Reproducible](https://tilas01.github.io/Ventoy-Reproducible/)

[Ventoy](https://github.com/ventoy/Ventoy) is genuinely good software. It turns
a USB stick into something you drop ISO files onto and boot, it supports
hundreds of distributions, and it is free software under the GPL. This project
is a fork of it, it is not a criticism of it, and nothing here suggests its
authors have done anything wrong.

It exists because of one property that has nothing to do with intent.

## The problem

Ventoy's repository contains **201 executable binaries**: 163 committed as
loose ELF and PE files, and 38 committed compressed, which a running system
unpacks and executes. Bootloaders, EFI drivers, kernel modules, Windows
executables. When you install Ventoy, those exact files are written to your USB
stick and your computer runs them before your operating system starts. (It used
to be 1079. Upstream cleared out 878 generated files in October 2026, which is
a real improvement.)

Not one of them was compiled by anybody outside the project.

There is no build you can watch, no log you can read, and no way to check that
`ventoy_x64.efi` in the repository is what its source code compiles to. You can
read every line of the C, and it tells you nothing about the binary sitting next
to it. The source being open does not make the binary open.

That is not an allegation, it is an absence. The Ventoy binaries may be
perfectly clean, and probably are. But "probably is" is not a security property,
and today no reader can do better than "probably is" no matter how careful they
are. Code that runs before your operating system, from a project used to install
operating systems, is a bad place to have to guess.

## What this fork does

Every binary is compiled by **GitHub Actions**, in the open, from source you can
read, in a container pinned by digest, with every compiler pinned by SHA-256.
Each one is built **twice**, in two differently named directories, and if the
two builds disagree by a single byte that file is reported as failing.

The result is a **signed manifest** naming every file, its size, its SHA-256 and
its BLAKE3, and a verdict for each. `ventoy-verify` checks the signature, then
checks every file. One command.

```bash
ventoy-verify release --key signing-key.asc
```

And the part most projects leave out: the manifest and the report **name every
file that did not reproduce and every file this project could not build at
all**. A gap nobody is told about is a gap nobody closes.

## Honest status

I don't rebuild all 201 files yet, and I won't claim to until I do.

| | |
|---|---|
| Source and a build recipe exist (142) | the self-contained C tools build here now; EDK2, GRUB2, iPXE, wimboot and the Windows tools are next |
| Third-party, pinned by official hash (17) | the Rocky Linux shim, Super-UEFIinSecureBoot files, ImDisk, a TinyCore kernel, BusyBox and smallz4 tools, DragonFly's dmsetup |
| Nothing documented anywhere (42) | 30 LiveCD kernel modules, 10 `vtloopex` device-mapper modules, Windows `bootmgr`, a FreeBSD module |

[`docs/BLOBS.md`](docs/BLOBS.md) goes through every group: what each file is,
who you're trusting for it, and what I'm doing about it. Every release also
publishes a `reproducibility-report.md` naming every file in each row.

Count them yourself:

```bash
python3 tools/inventory/inventory.py --print-counts
```

Checking upstream's compilers also turned up something in its favour.
Upstream re-hosts seven build dependencies and downloads them with no
verification. Two are byte-identical to their originals: `musl-1.2.1.tar.gz`
matches musl.libc.org and `grub-2.04.tar.xz` matches ftp.gnu.org. The edk2
archive comes straight from tianocore. The other four, including three prebuilt
GCC cross toolchains, have no canonical source to compare against. All seven
are pinned in [`tools/build/toolchains.lock`](tools/build/toolchains.lock).

## Install `ventoy-verify`

<details>
<summary><b>Linux, macOS, and the BSDs</b></summary>

```bash
# From a release
curl -LO https://github.com/tilas01/Ventoy-Reproducible/releases/latest/download/ventoy-verify-x86_64-unknown-linux-gnu
chmod +x ventoy-verify-x86_64-unknown-linux-gnu
sudo mv ventoy-verify-x86_64-unknown-linux-gnu /usr/local/bin/ventoy-verify

# Or build it, which is the point of the exercise
git clone https://github.com/tilas01/Ventoy-Reproducible
cd Ventoy-Reproducible/tools/ventoy-verify
cargo build --release --locked
./target/release/ventoy-verify --help
```

</details>

<details>
<summary><b>Windows</b></summary>

```powershell
# Download ventoy-verify-x86_64-pc-windows-msvc.exe from the releases page,
# then from the folder you put it in:
.\ventoy-verify.exe --help
```

Or build it with `cargo build --release --locked` in `tools\ventoy-verify`.

</details>

<details>
<summary><b>A window, if you would rather not use a terminal</b></summary>

```bash
cargo build --release -p ventoy-verify-gui
./target/release/ventoy-verify-gui
```

Choose the release folder, the manifest, and the public key. It shows the same
answer the command line does, and it never counts a file it did not build as a
file it verified.

</details>

## Verify a release

```bash
ventoy-verify release --root . --key signing-key.asc
```

That checks the signature over `manifest.json` first, and reads nothing from the
manifest until the signature passes. Then it hashes every file the manifest
names and reports what it found, failures first.

**There is no keyring, and that is the point.** `gpg --verify` exits zero for a
signature made by *any* key you have ever imported, so somebody who once
imported a key from a forum post gets a green tick from a file that person
signed. `ventoy-verify` takes one key file and verifies against exactly that
certificate. A signature by anything else is a failure, with both fingerprints
printed.

Exit codes are `0` for a pass, `1` for a verification failure, and `2` for
"the check could not be run", because in a script "the release is bad" and "you
typed the wrong path" deserve different reactions.

Without the tool, and checking rather less:

```bash
gpg --verify SHA256SUMS.asc SHA256SUMS
sha256sum -c SHA256SUMS
```

## Platforms

Every platform Ventoy itself supports is in scope: **x86_64**, **i386**,
**aarch64** and **mips64el** for Linux, **Windows** 10 and 11 including ARM64,
and the BSD kernel modules for **FreeBSD**, **MidnightBSD**, **pfSense**,
**ClonOS** and **DragonFly**. `ventoy-verify` itself is built for seven targets
across Linux, Windows and macOS.

Reproducibility is per-target. A Linux x86-64 build reproducing says nothing
about aarch64, and the manifest never implies otherwise.

## Staying level with upstream

A scheduled workflow checks `ventoy/Ventoy` **every ten minutes**. When upstream
commits, this fork merges and rebuilds. When upstream publishes a release, this
fork builds and publishes a matching one tagged `<upstream tag>+repro.N`, so you
can always tell which Ventoy you are holding.

If a merge conflicts it stops and opens an issue rather than guessing. This is a
repository full of bootloaders.

## Documentation

| | |
|---|---|
| [`docs/WHITEPAPER.md`](docs/WHITEPAPER.md) | The full argument, the threat model, and what this does not prove |
| [`docs/REPRODUCIBLE_BUILDS.md`](docs/REPRODUCIBLE_BUILDS.md) | Every source of nondeterminism and the pin for each |
| [`docs/VERIFYING.md`](docs/VERIFYING.md) | Checking a release, in detail, including what each failure means |
| [`docs/SIGNING.md`](docs/SIGNING.md) | The signing key, its fingerprint, and how to check it against a second source |
| [`docs/UPSTREAM_SYNC.md`](docs/UPSTREAM_SYNC.md) | How this fork tracks Ventoy, and what happens when it cannot |

## What this does not prove

Said here rather than in an appendix, because it is the part that makes the rest
credible.

- A reproducible build proves a binary follows from its source under a given
  toolchain. It does **not** prove the source is safe. Nobody here has audited
  Ventoy's C.
- It does **not** prove the compiler is honest. Guarding against that needs
  diverse double-compilation, which this project does not do. Four of the seven
  pinned toolchains are prebuilt binaries with no canonical source.
- Pinning a compiler by hash fixes *which* unverified compiler you get. That is
  a smaller claim than it sounds, and it is the one being made.
- Twenty files are third-party signed binaries this project can only pin. They
  are counted separately from files it compiled, everywhere, always.
- Where our build differs from the binary upstream committed, that is reported
  as a difference to investigate. It is not evidence of wrongdoing, and the
  usual cause is a toolchain difference.

## Credits

Ventoy is written and maintained by **longpanda** and its contributors, and all
of the actual functionality is their work. I've added a build pipeline, a
verifier and documentation around it, and I don't claim any credit for Ventoy
itself.

I maintain this fork and hold the copyright in what I've added. I wrote a lot
of it with help from Claude, Anthropic's AI assistant, and I review, build and
test every change before it goes in.

## Licence

**GPL-3.0-or-later.** See [`COPYING`](COPYING). Please read the
[legal notice](legal-policies/NOTICE.md) too. It covers the warranty, what this
project does and doesn't prove, and the third-party files.

Ventoy's own source files carry the wording "either version 3 of the License,
or (at your option) any later version", so distributing this fork under
GPL-3.0-or-later is permitted by the licence upstream chose. The material this
fork adds is under the same terms.

The third-party binaries this repository pins but does not build are each under
their own licence and belong to their own projects. They are listed in
`manifest.json` with `"origin": "upstream-binary"`, which is also how the
verifier reports them.
