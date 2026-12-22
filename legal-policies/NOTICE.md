<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Notice

Please read this before you rely on anything this project publishes.

## What a reproducible build proves

It shows that a binary came from its source code. That's all. It doesn't show
the source is safe, and I haven't audited Ventoy's C code. It doesn't show the
compiler is honest either. Four of the seven toolchains I pin are prebuilt
binaries with no canonical source to compare them against, and a compromised
compiler would reproduce its own backdoor perfectly.

The full list of limits is in the README under "What this does not prove", and
in [`docs/WHITEPAPER.md`](../docs/WHITEPAPER.md).

## This is not Ventoy

This is a fork of [Ventoy](https://github.com/ventoy/Ventoy). It isn't made or
endorsed by the Ventoy developers. It isn't a criticism of them, and I have no
evidence that they've done anything wrong. My point is that a binary nobody can
rebuild can't be checked, whoever made it.

## No warranty

This is free software under the GNU General Public License, version 3 or (at
your option) any later version. The full text is in [`COPYING`](../COPYING).

It comes with **no warranty of any kind**, to the extent the law allows. You
are writing bootloaders to removable drives at your own risk. Back up anything
you care about first.

## Third-party files

Some files in this repository are third-party binaries that I pin by hash but
can't build. They stay under their own licences and belong to their own
projects. Each one is marked `"origin": "upstream-binary"` in every release
manifest.

## Privacy

The website has no scripts, cookies, analytics or third-party requests. GitHub
hosts it, so GitHub's own server logs apply. I never see them.

## Contact

Please report problems, including security issues that are safe to discuss in
public, in the [issue tracker](https://github.com/tilas01/Ventoy-Reproducible/issues).
