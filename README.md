<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

![LibreVentoy: Ventoy, reproducible and libre](assets/banner.svg)

# LibreVentoy

**Ventoy, with every file built from source or checked against the people who made it.**

### [tilas01.github.io/LibreVentoy](https://tilas01.github.io/LibreVentoy/)

[Ventoy](https://github.com/ventoy/Ventoy) turns a USB stick into something you
drop ISO files onto and boot. It's good software and free software, and this
fork isn't a criticism of it. LibreVentoy is the same Ventoy, kept level with
upstream every thirty minutes, with one difference: you don't have to take any
binary on trust.

## Two builds, one release

Every release has both, side by side, with one signed `SHA256SUMS` covering
everything.

| | **libre** | **checked** |
|---|---|---|
| What's in it | only files I built from source, twice, byte for byte the same | the libre build, plus a handful of files that only their makers can produce |
| Where the extra files come from | nothing extra | fetched from the maker at build time, never committed to this repository |
| How the extra files are trusted | nothing to trust | full SHA-256 must match the maker's published hash, and the maker's signature must check out (GPG, or Authenticode and UEFI signatures for Windows and boot files) |
| Who it's for | anyone who wants only free software on their stick | anyone who needs the few things the libre build can't do |

If you're not sure, take **checked**. It works everywhere upstream Ventoy does.
Take **libre** if free software only matters more to you than the short list
below.

## What the libre build can't do

- **32-bit UEFI machines with Secure Boot on.** Turn Secure Boot off on those
  (mostly old, cheap tablets). 64-bit Secure Boot works in both builds.
- **Some WinPE-style ISOs on old BIOS machines**, when they boot through
  wimboot. The checked build handles these. Windows installer ISOs and anything
  on UEFI work in both.
- **Kerio Control ISOs**, until I can rebuild their module from source.
- **The Ventoy LiveCD and DragonFly BSD ISOs**, until I've rebuilt them from
  source. When the LiveCD comes back, hardware that needs non-free firmware
  won't work in it.

Everything else works the same in both builds. Each release's notes say
exactly what has changed on this list.

## Checking what you downloaded

You need two files from the release besides your download: `SHA256SUMS` and
`SHA256SUMS.asc`, and my public key from [`docs/keys/`](docs/keys/).

```bash
gpg --import docs/keys/libreventoy-signing-key.asc
gpg --verify SHA256SUMS.asc SHA256SUMS
sha256sum -c --ignore-missing SHA256SUMS
```

The key's fingerprint is

```
2F7D B931 4196 855C A494  57E5 27C0 C250 44CC EC81
```

Check it against the one on my GitHub profile before you trust it. `gpg` says
"Good signature" for any key you've ever imported, so `ventoy-verify` below is
stricter: it accepts only the one key you give it.

```bash
ventoy-verify release --root . --key libreventoy-signing-key.asc
```

It checks the signature first, then every file's full SHA-256, and says for each
file whether I built it or checked it against its maker. A file it can't
account for is a failure, never a pass.

## Install `ventoy-verify`

<details>
<summary><b>Linux, macOS, and the BSDs</b></summary>

```bash
# From a release
curl -LO https://github.com/tilas01/LibreVentoy/releases/latest/download/ventoy-verify-x86_64-unknown-linux-gnu
chmod +x ventoy-verify-x86_64-unknown-linux-gnu
sudo mv ventoy-verify-x86_64-unknown-linux-gnu /usr/local/bin/ventoy-verify

# Or build it, which is the point of the exercise
git clone https://github.com/tilas01/LibreVentoy
cd LibreVentoy/tools/ventoy-verify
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

## Secure Boot

Secure Boot stays on and is never tricked. The stick starts a Microsoft-signed
shim from Rocky Linux, which is free software, checked against Rocky's signed
package. The first time you boot with Secure Boot on, you enrol my key once:

1. Boot the stick. A blue screen says "Verification failed". Choose **OK**.
2. In MokManager, choose **Enroll key from disk**.
3. Open the **VTOYEFI** partition and pick **LIBREVENTOY_KEY.cer**.
4. Choose **Continue**, then **Yes**, then **Reboot**.

After that, each distro boots through its own signed loader. A distro that
signs nothing still needs its own hash enrolled the same way, or Secure Boot
turned off. The full steps, with what each screen means, are in
[`docs/SECURE_BOOT.md`](docs/SECURE_BOOT.md).

## How I keep it honest

- **No proprietary file is ever committed.** A check runs on every upstream
  merge, and any new binary that isn't built here or checked against its maker
  stops the merge and opens an issue.
- **Level with upstream.** A workflow checks Ventoy every thirty minutes and
  merges only when that check passes.
- **Every replacement has its own branch**, `blob/<name>`, with the recipe and
  the expected hash, so you can rebuild it yourself.
- **Releases are signed on my own computer** and published only when every
  file is in place. Release immutability is on, so a published release can
  never be changed. See [`docs/RELEASING.md`](docs/RELEASING.md).

The details are in [`docs/BUILDS.md`](docs/BUILDS.md) and the
[wiki](https://github.com/tilas01/LibreVentoy/wiki).

## Documentation

- [`docs/BUILDS.md`](docs/BUILDS.md): the two builds, every file and where it comes from
- [`docs/SECURE_BOOT.md`](docs/SECURE_BOOT.md): Secure Boot, step by step
- [`docs/VERIFYING.md`](docs/VERIFYING.md): checking a release by hand or with `ventoy-verify`
- [`docs/BLOBS.md`](docs/BLOBS.md): the history of every binary Ventoy shipped
- [`docs/UPSTREAM_SYNC.md`](docs/UPSTREAM_SYNC.md): how I stay level with Ventoy
- [`docs/SIGNING.md`](docs/SIGNING.md): my signing key and how releases are signed
- [`docs/RELEASING.md`](docs/RELEASING.md): draft first, then publish, because releases can't change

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

The maker files that the checked build fetches are each under their own
licence and belong to their own projects. They are never committed here. They
are listed in `manifest.json` with `"origin": "maker-checked"`, which is also
how the verifier reports them.
