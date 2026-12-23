# Which build should I use?

Each release has two builds of the same Ventoy version.

**checked** does everything upstream Ventoy does. It includes a few files that
only their makers can produce, like a Windows driver signed by its author.
Those are downloaded from the maker when I build the release and only go in
after their hash and signature check out. They're never stored in my
repository.

**libre** contains only files I built from source myself, twice, with the same
bytes both times. It does almost everything the checked build does. The
differences are on the [limits page](Limits).

If you're not sure, use **checked**. If you want only free software on your
stick and the limits don't affect you, use **libre**.

Both are covered by the same signed `SHA256SUMS`, so you
[check them the same way](Verify-a-download).
