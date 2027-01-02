<p align="center"><img src=".github/readme/banner.svg" alt="eos-orbdata: Icons and pictures of the desktop" width="100%"></p>

![fork of: redox-os/orbdata](.github/readme/fork.svg) ![license: MIT](.github/readme/license.svg) ![branch: master](.github/readme/branch.svg)

[**E-OS**](https://gitlab.com/E-ForgeDev/e-os) · [**Upstream**](https://gitlab.redox-os.org/redox-os/orbdata) · [**Polski**](README.pl.md)

Wallpapers, icons and the login background.

## Place in the system

```text
eos-orbdata → eos-orbutils
```

## What we changed and why

| Area | Change | Why |
|---|---|---|
| Look | The Grafit wallpaper, login background and colours | The system has one look |

These are the main ones. Everything we added is in the [history of `master`](https://gitlab.com/E-ForgeDev/eos-orbdata/-/commits/master).

## Build

The main repository builds it as part of the system, from [`recipes/gui/orbdata/recipe.toml`](https://gitlab.com/E-ForgeDev/e-os/-/blob/main/recipes/gui/orbdata/recipe.toml):

```sh
git clone https://gitlab.com/E-ForgeDev/e-os.git && cd e-os
bash scripts/eos-build.sh x86_64
```

---

[Report a vulnerability](https://gitlab.com/E-ForgeDev/e-os/-/blob/main/SECURITY.md) · MIT, as upstream · Developed on GitLab, copied to GitHub
