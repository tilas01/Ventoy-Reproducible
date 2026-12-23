<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# How a release is made

Release immutability is on for this repository. Once a release is published,
none of its files can be added, removed or replaced, and its tag can't move. So
every release is finished as a draft first.

1. **CI builds a draft.** The release workflow builds both targets (libre and
   checked), writes `SHA256SUMS`, `manifest.json` and the reproducibility report,
   and uploads all of them to a draft release. Nothing is public yet.
2. **I check it as final, with a local preview.** Because a published release
   can never change, I audit the draft as if it were already public. On my own
   computer I download every file in the draft and look at exactly what will be
   published: the rendered release notes, every asset with its size and full
   SHA-256, and the result of `ventoy-verify release` and `gpg --verify`. If
   anything in the preview is wrong, I fix the draft, never the published
   release.

   ```bash
   mkdir preview && cd preview
   gh release download TAG -R tilas01/LibreVentoy
   gh release view TAG -R tilas01/LibreVentoy        # the notes as they'll appear
   ls -l && sha256sum *                               # every asset and its hash
   ventoy-verify release --root . --key libreventoy-signing-key.asc
   ```
3. **I sign it on my own computer.**

   ```bash
   gh release download TAG -R tilas01/LibreVentoy -p SHA256SUMS
   gpg --local-user 27C0C25044CCEC81 --armor --detach-sign SHA256SUMS
   gh release upload TAG -R tilas01/LibreVentoy SHA256SUMS.asc
   ```

4. **I publish it.** `gh release edit TAG -R tilas01/LibreVentoy --draft=false`.
   From this moment nothing in the release can change.

If something is wrong after publishing, I don't edit the release. I publish a
new one with the next version number and say in its notes what was wrong with
the previous one.

Before publishing, every file must be in the draft: both builds for every
platform, `SHA256SUMS`, `SHA256SUMS.asc`, `manifest.json`,
`reproducibility-report.md` and the release notes. A missing file can't be added
later.
