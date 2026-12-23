# Secure Boot

Secure Boot stays on. LibreVentoy uses Rocky Linux's Microsoft-signed shim,
checked against Rocky's signed package, and you enrol my key once.

1. Boot the stick. On the blue "Verification failed" screen, choose **OK**.
2. Choose **Enroll key from disk**.
3. Pick **VTOYEFI**, then **LIBREVENTOY_KEY.cer**.
4. Choose **Continue**, **Yes**, then **Reboot**.

After that, every distro that signs its boot files boots with Secure Boot on.
A distro that doesn't sign anything needs its kernel hash enrolled the same way
(**Enroll hash from disk**), or Secure Boot off.

32-bit UEFI machines can't use Secure Boot with the libre build. Turn it off on
those, or use the checked build.

More detail: [`docs/SECURE_BOOT.md`](https://github.com/tilas01/LibreVentoy/blob/main/docs/SECURE_BOOT.md).
