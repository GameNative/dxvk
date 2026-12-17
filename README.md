# GameNative DXVK

Upstream [DXVK](https://github.com/doitsujin/dxvk) plus a small patch series, built for GameNative.

- `DXVK_TAG` is the upstream tag the patches apply to.
- `patches/` is applied in order with `git am`.
- CI builds every push and attaches two packages to each `v<version>-gn<n>` tag:
  - `dxvk-<version>.wcp`: x64 + x86, for x86_64 Proton.
  - `dxvk-<version>-arm64ec.wcp`: ARM64X + x86, for ARM64EC Proton.

## Patches

| Patch | What it does | Origin |
|---|---|---|
| 0001 | Keyed-mutex shared textures work when the driver cannot export timeline semaphores (Turnip and the Qualcomm driver on Android). Fixes green video in Unreal Engine games. | [Allie9Lives/PukeyDS](https://github.com/Allie9Lives/PukeyDS), butilly/dxvk#29 |
| 0002 | Asynchronous pipeline compilation (`DXVK_ASYNC=1`). | [Ph42oN/dxvk-gplasync](https://gitlab.com/Ph42oN/dxvk-gplasync) |

## Moving to a new DXVK release

```bash
git clone https://github.com/doitsujin/dxvk.git && cd dxvk
git checkout -b gn <new tag>
git am ../patches/*.patch      # fix any conflicts, then git am --continue
git format-patch --zero-commit --no-signature -o ../patches <new tag>
```

Write the new tag to `DXVK_TAG`, remove patches that upstream merged, push, and tag `v<version>-gn1` once CI passes.
