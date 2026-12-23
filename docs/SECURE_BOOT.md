<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Secure Boot, step by step

LibreVentoy never switches Secure Boot off and never tricks it. It uses the
normal route every major Linux distribution uses.

## How it works

1. Your firmware trusts files signed by Microsoft's UEFI certificate.
2. The stick starts Rocky Linux's shim, which Microsoft signed. Shim is free
   software, and I check this copy against Rocky's signed package.
3. Shim then asks MokManager whether you trust LibreVentoy's key. You answer
   that once.
4. From then on, shim trusts my GRUB, and my GRUB hands each ISO to that
   distro's own signed loader. Each distro keeps its own chain of signatures.

## Enrolling my key, the first time

1. Boot the stick with Secure Boot on. A blue screen says
   "Verification failed: (0x1A) Security Violation". That's expected. Choose **OK**.
2. MokManager opens. Choose **Enroll key from disk**.
3. Pick the **VTOYEFI** partition, then **LIBREVENTOY_KEY.cer**.
4. Choose **Continue**, then **Yes**.
5. Choose **Reboot**. The stick now boots normally.

You only do this once per computer. The key stays in that computer's MOK list
until you remove it with `mokutil --delete` or from MokManager.

## Distros that don't sign their boot files

A few distributions ship no signed loader at all. For those, either:

- enrol that distro's kernel hash once in MokManager (**Enroll hash from disk**), or
- turn Secure Boot off for that machine.

No signature I could add would fix an unsigned distro.

## What I can't do

- **32-bit UEFI with Secure Boot on:** the libre build can't, because only
  Microsoft can sign a 32-bit shim, and I only ship one whose source is public
  and checked.
- **Old shims stop working:** Microsoft and the shim developers revoke old
  shims over time. If a computer with newer firmware refuses the stick, update
  to the latest release, which carries Rocky's newest shim.

## Later

I plan to submit LibreVentoy's own shim to the public shim-review process, so
it no longer depends on Rocky Linux's. That needs a registered organisation,
an EV code-signing certificate and a hardware security module, so it comes
after the project has a steady release history.
