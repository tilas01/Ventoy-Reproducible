# What the libre build can't do

The checked build does everything upstream Ventoy does. The libre build leaves
out a few files that I can't build from source, so these don't work in it:

| What | Why | What to do |
|---|---|---|
| Secure Boot on 32-bit UEFI machines | only Microsoft can sign a 32-bit shim | turn Secure Boot off on that machine, or use checked |
| Some WinPE ISOs on old BIOS machines, through wimboot | they need Microsoft's boot manager | use checked, or boot in UEFI mode |
| Mounting ISOs inside Windows setup with ImDisk | 64-bit Windows only loads drivers its author signed | use checked |
| Kerio Control ISOs | its kernel module isn't rebuilt from source yet | wait for a later release |
| The Ventoy LiveCD | it's being rebuilt from source | use the normal USB install |
| DragonFly BSD ISOs | being rebuilt from source | wait for a later release |

When the LiveCD comes back, it won't include non-free firmware, so hardware
that needs firmware to start won't work in it.

Each release's notes say what has changed on this list.
