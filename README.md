# GameNative DXVK

Upstream [DXVK](https://github.com/doitsujin/dxvk) plus a small patch series, built for GameNative.

- `DXVK_TAG` is the upstream tag the patches apply to.
- `patches/` is applied in order with `git am`.
- CI builds every push and attaches two packages to each `v<version>-gn<n>` tag:
  - `dxvk-<version>.wcp`: x64 + x86, for x86_64 Proton.
  - `dxvk-<version>-arm64ec.wcp`: ARM64X + x86, for ARM64EC Proton.

## Staying up to date

The Upstream workflow runs daily. It mirrors upstream `master` to our `master`, checks that the patches still apply to it, and opens a `dxvk-<version>` PR when upstream tags a release the patches apply to. If they do not apply, the run fails and the patches need updating by hand (below). Upstream commits that change `.github/workflows` need a `SYNC_TOKEN` secret with the workflow scope to mirror.

## Patches

| Patch | What it does | Origin |
|---|---|---|
| 0001 | Keyed-mutex shared textures work when the driver cannot export timeline semaphores (Turnip and the Qualcomm driver on Android). Fixes green video in Unreal Engine games. | [Allie9Lives/PukeyDS](https://github.com/Allie9Lives/PukeyDS), butilly/dxvk#29 |
| 0002 | Asynchronous pipeline compilation (`DXVK_ASYNC=1`). | [Ph42oN/dxvk-gplasync](https://gitlab.com/Ph42oN/dxvk-gplasync) |
| 0003 | Runs on drivers without 8-bit and 16-bit storage buffer access (Turnip on Adreno a6xx). The D3D9 software vertex processing shader stores 32-bit words. | GameNative |

## Moving to a new DXVK release

```bash
git clone https://github.com/doitsujin/dxvk.git && cd dxvk
git checkout -b gn <new tag>
git am ../patches/*.patch      # fix any conflicts, then git am --continue
git format-patch --zero-commit --no-signature -o ../patches <new tag>
```

Write the new tag to `DXVK_TAG`, remove patches that upstream merged, push, and tag `v<version>-gn1` once CI passes.
