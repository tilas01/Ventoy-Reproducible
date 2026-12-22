<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Every binary that's left, and what I can do about each one

Last checked against upstream commit `a54d7d29` (Ventoy 1.1.19, 7 December 2026).

## The short version

In October 2026 upstream removed 878 prebuilt files from the tree in a commit
titled "Blob Clear", because they were build outputs that had been committed by
mistake. That's a big improvement and it's worth saying so. Most of the GRUB2
modules this project used to worry about are gone.

What's left is **201 executable files**: 163 plain ELF or PE files and 38
compressed ones. They fall into three groups:

| Group | Files | What it means |
|---|---|---|
| A. Source and a build recipe exist | 142 | Can be rebuilt and compared. Some of them already are, and the rest is engineering work. |
| B. Third-party, with an official download and hash | 17 | Can't be rebuilt in any useful way, but every byte can be checked against the original project's own release. |
| C. Nothing documented at all | 42 | No source, no recipe, no hash. These are the ones I care most about. |

Group C is where an attacker would hide something if they ever got commit
access to Ventoy. Nobody can rebuild these files and nobody can check them
against anything, so a swapped file wouldn't be noticed.

## Group C: the 42 undocumented files

### 30 Linux kernel modules in `LiveCD/VTOY/ventoy/drivers/`

USB, SCSI and RAID drivers (`xhci-hcd.ko`, `megaraid_sas.ko`, `mptsas.ko` and
others) used only by the Ventoy LiveCD, which is a separate small ISO and not
part of the normal USB install.

The LiveCD boots a TinyCore Linux 11.0 kernel. These modules have to match that
exact kernel build, so they almost certainly came from TinyCore's own module
packages for 11.0. I haven't confirmed that yet.

**What I can do:**
1. Download TinyCore 11.0's official `.tcz` module packages, unpack them and
   compare hashes. If they match, these move to group B and the trust question
   becomes "do you trust TinyCore", which has a real answer.
2. If they don't match, rebuild them from the TinyCore 11.0 kernel source and
   config, which TinyCore publishes.
3. If neither works, leave them out of my LiveCD build. A LiveCD without some
   rare RAID and USB drivers still works on most machines.

### 10 `dm-mod.ko` and `dax.ko` modules in `IMG/vtloopex/`

Device-mapper kernel modules for eight small distributions (LibreELEC, CRUX,
Dragora, Kerio, Lakka, Vine), each built for one specific kernel version.
Ventoy injects them at boot so those distributions can mount the ISO. Each one
is only loaded when you boot that particular distribution.

**What I can do:**
1. Find the matching kernel package from each distribution's own archive and
   compare hashes. Old releases of small distributions are often hard to find,
   so this may only work for some of them.
2. Rebuild them from the kernel.org source for that version. The catch is that
   a module has to match the distribution's exact kernel config, and I'd need
   that config to get identical output.
3. Drop the ones I can't verify. Booting LibreELEC 9 or Vine Linux 6 from
   Ventoy is a rare case, and the cost of losing it is small next to shipping
   something nobody can check.

### `INSTALL/ventoy/common_bootmgr.xz`

This is Microsoft's Windows Boot Manager, compressed. Ventoy uses it to boot
Windows ISOs. It can't be built from source because Microsoft doesn't publish
the source, and its value comes from Microsoft's Authenticode signature anyway.

**What I can do:** decompress it in CI and check that it carries a valid
Microsoft signature. That doesn't prove it's the newest or the safest
bootmgr, but it does prove it's Microsoft's and wasn't edited, which is the
attack that matters here. I can also record which Windows release it matches.

### `Unix/ventoy_unix/FreeBSD/geom_ventoy_ko/15.x/64/geom_ventoy.ko.xz`

Ventoy's own FreeBSD kernel module. The source is in the repository under
`Unix/ventoy_unix_src`, but no recipe is documented for this build.

**What I can do:** build it in CI inside a FreeBSD 15 virtual machine.
GitHub's Linux runners can run one. This moves the file into group A.

## Group B: the 17 third-party files

These are pinned by hash in `DOC/BuildVentoyFromSource.txt` and come from
named projects: BusyBox binaries (`ash`, `ar`, `inotifyd`), smallz4 (`lz4cat`),
ImDisk (6 Windows files), a DragonFly BSD `dmsetup`, the TinyCore kernel, and
five UEFI Secure Boot files (Rocky Linux's shim and MokManager, plus three from
Super-UEFIinSecureBoot-Disk).

**What I already do:** record their hashes in the manifest and label them
"not built here" everywhere.

**What I'll add:** a CI job that downloads each file from its official source
on every run and checks the hash, so that a silent swap in Ventoy's tree fails
the build. For the Secure Boot files I'll also check the signatures. Shims
have to be signed by Microsoft to be useful, so rebuilding them would make
them useless anyway.

The trust here is in those other projects, not in Ventoy's developers. A
Rocky Linux shim is checked by Rocky Linux and Microsoft, and that's more
eyes than any of us can offer.

## Group A: the 142 files with source

These include the Linux helper tools, `vtoytool`, the cpio initramfs tools,
the EFI drivers (`ventoy_x64.efi` and the rest), the GRUB EFI loaders, iPXE,
wimboot, the GUI launchers and the Windows `Ventoy2Disk.exe`.

The self-contained C tools already build in CI. Next, in order:

1. EDK2 (`ventoy_*.efi`, `vtoyutil_*.efi`, `iso9660_*.efi`, `udf_*.efi`). The
   build script exists and needs turning on in CI.
2. GRUB2 EFI loaders (`BOOTAA64.EFI`, `grubx64_real.efi` and the LiveCD ones).
3. iPXE and wimboot.
4. Windows executables, on a GitHub Windows runner.
5. MIPS builds, which need the pinned MIPS cross-compiler.

## Why hasn't upstream done this already?

It's possible, and nothing technical stops it. It's just a lot of work.

- **There are a lot of toolchains.** Ventoy targets x86, x86-64, ARM64 and
  MIPS, on Linux, Windows, FreeBSD and UEFI. Each one needs its own
  cross-compiler, and the current build relies on CentOS 7 plus several
  prebuilt GCC toolchains.
- **It's mostly one person.** longpanda maintains Ventoy largely alone, and
  supporting hundreds of distributions takes most of that time.
- **Some files can't be rebuilt by anyone.** Secure Boot shims and Microsoft's
  bootmgr only work because of their signatures. For those, checking against
  the vendor is the best anyone can do, upstream included.
- **Upstream is moving in this direction.** The October "Blob Clear" commit and
  `BLOB_List.md` are both steps toward it. This project mostly adds automation
  and a public record.

## How you can check it yourself

You don't have to trust my CI either:

1. Run `python3 tools/inventory/inventory.py --print-counts` to count the files
   yourself.
2. Follow `docs/REPRODUCIBLE_BUILDS.md` to rebuild group A in the same pinned
   container and compare the hashes with the release manifest.
3. For group B, download each file from the URL in
   `DOC/BuildVentoyFromSource.txt` and compare it with `sha256sum`.
4. For group C, there's nothing to check against yet. That's exactly why it
   needs fixing.

## My plan

1. Group C first. Check the 30 LiveCD drivers and the 10 vtloopex modules
   against their official sources. Check bootmgr's Microsoft signature. Build
   the FreeBSD module in a VM.
2. Add a CI check that re-downloads group B from official sources.
3. Turn on the EDK2 and GRUB2 builds, then the Windows builds.
4. If a group C file can't be verified any of these ways, my release leaves it
   out and the release notes say which feature that affects.
