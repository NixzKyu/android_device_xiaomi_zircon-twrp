# TWRP Device Tree - Redmi Note 13 Pro+ 5G (zircon)

TWRP 3.7.1 device tree for **Redmi Note 13 Pro+ 5G** (`zircon`, MT6886).

- Maintainer: [NixzKyu](https://github.com/NixzKyu)
- Version: TWRP 3.7.1
- Build target: `twrp_zircon-eng` (`vendorbootimage`)
- Base tree: [mominqimiang](https://github.com/mominqimiang/device_xiaomi_zircon_twrp)

## Device

| Property | Value |
|---|---|
| Device | Redmi Note 13 Pro+ 5G (`zircon`) |
| SoC | MediaTek Dimensity 7200-Ultra (MT6886) |
| Display | 1220x2712 |
| Slot | A/B, virtual A/B |
| Recovery | `vendor_boot` (v4), no separate recovery partition |
| FS | dynamic partitions / super (erofs) |

## What's in this tree

- `vendor_boot` recovery build for zircon (A/B).
- `res/` contains TWRP twres base (android-12.1 / 3.7.1) with manual UI/lang edits.
- Custom languages: `id.xml` / `id_ID.xml` (Indonesian), `jv.xml` (Javanese).
- About page includes maintainer info, GitHub link, and credits.

## Build

```bash
lunch twrp_zircon-eng
mka vendorbootimage
```

Output:

```text
out/target/product/zircon/vendor_boot.img
```

## GitHub Actions

Workflow: `.github/workflows/build_twrp.yml`

It only builds and uploads artifacts (no auto release):
- `*-Enforcing-vendor_boot.img`
- `*-Permissive-vendor_boot.img`
- `sha256sums.txt`

## Flash

```bash
fastboot flash vendor_boot vendor_boot.img
fastboot reboot recovery
```

## Notes

- For `zircon` only. Don't flash this on other devices.
- Unlocking/flashing can wipe data. Back up first.
- Decryption may or may not work depending on ROM/firmware/build.

## Credits

- [NixzKyu](https://github.com/NixzKyu)
- [mominqimiang](https://github.com/mominqimiang/device_xiaomi_zircon_twrp) (base tree)
- [TeamWin](https://github.com/TeamWin)
