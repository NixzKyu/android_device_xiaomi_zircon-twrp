# TWRP Device Tree for Redmi Note 13 Pro+ 5G (zircon)

TWRP 3.7.1 device tree for the **Redmi Note 13 Pro+ 5G** (`zircon`, MT6886).

- Maintainer: [NixzKyu](https://github.com/NixzKyu)
- TWRP version: 3.7.1
- Build target: `twrp_zircon-eng` (`vendorbootimage`)
- Base tree: [mominqimiang](https://github.com/mominqimiang/device_xiaomi_zircon_twrp)

## Device Specifications

| Property | Value |
|---|---|
| Device | Redmi Note 13 Pro+ 5G (`zircon`) |
| SoC | MediaTek Dimensity 7200-Ultra (MT6886) |
| Display | 1220 x 2712, 120 Hz |
| Slot layout | A/B, Virtual A/B |
| Recovery | `vendor_boot` (header v4), no dedicated recovery partition |
| Filesystem | Dynamic partitions / super (erofs) |
| Encryption | FBE v2 (metadata encryption), MITEE/keymint |

## Recovery Details

- **Recovery type:** Vendor boot ramdisk recovery (`vendor_boot`).
- **Decryption:** FBE metadata decryption support is included (MITEE/keymint/gatekeeper). Decryption depends on ROM, firmware, and build; if decryption fails, use the permissive build or flash/backup from fastboot.
- **Fastbootd:** Included.
- **ADB / MTP / OTG:** Supported by TWRP (device/ROM dependent).
- **Theme/UI:** Portrait HDPI theme (`res/` / `twres`) based on TWRP 3.7.1 (Android 12.1), with custom layout adjustments for the 1220 x 2712 panel.
- **Languages:** Includes standard TWRP languages plus Indonesian (`id.xml`) fixes and Javanese (`jv.xml`).

## Features

- A/B and Virtual A/B slot handling
- Dynamic partition (super) support
- Fastbootd
- ADB sideload
- Backup and restore
- File manager and terminal
- NTFS/exFAT/F2FS/ext4 support
- Logcat/logd for debugging

## Build

```bash
. build/envsetup.sh
lunch twrp_zircon-eng
mka vendorbootimage
```

Output:

```text
out/target/product/zircon/vendor_boot.img
```

## Flash

> Unlocking the bootloader and flashing images can wipe data. Back up important data before proceeding.

```bash
fastboot flash vendor_boot vendor_boot.img
fastboot reboot recovery
```

If needed, boot temporarily first:

```bash
fastboot boot vendor_boot.img
```

## Notes

- This tree is for `zircon` only. Do not flash it on other devices.
- Use the **Permissive** build if SELinux causes issues during troubleshooting.
- If the device gets stuck during decryption/boot, collect `recovery.log` or logcat for debugging.

## Credits

- [NixzKyu](https://github.com/NixzKyu) (maintainer)
- [mominqimiang](https://github.com/mominqimiang/device_xiaomi_zircon_twrp) (base tree)
- [TeamWin](https://github.com/TeamWin/android_bootable_recovery) (TWRP)
