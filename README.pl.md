<p align="center"><img src=".github/readme/banner.pl.svg" alt="eos-orbdata: Ikony i obrazy pulpitu" width="100%"></p>

![fork of: redox-os/orbdata](.github/readme/fork.svg) ![license: MIT](.github/readme/license.svg) ![branch: master](.github/readme/branch.svg)

[**E-OS**](https://gitlab.com/E-ForgeDev/e-os) · [**Upstream**](https://gitlab.redox-os.org/redox-os/orbdata) · [**English**](README.md)

Tapety, ikony i tło ekranu logowania.

## Miejsce w systemie

```text
eos-orbdata → eos-orbutils
```

## Co zmieniliśmy i dlaczego

| Obszar | Zmiana | Po co |
|---|---|---|
| Wygląd | Tapeta, tło logowania i kolory Grafit | System ma spójny wygląd |

To najważniejsze zmiany. Wszystko, co dodaliśmy, jest w [historii gałęzi `master`](https://gitlab.com/E-ForgeDev/eos-orbdata/-/commits/master).

## Budowa

Buduje je główne repozytorium jako część systemu, według [`recipes/gui/orbdata/recipe.toml`](https://gitlab.com/E-ForgeDev/e-os/-/blob/main/recipes/gui/orbdata/recipe.toml):

```sh
git clone https://gitlab.com/E-ForgeDev/e-os.git && cd e-os
bash scripts/eos-build.sh x86_64
```

---

[Zgłoś lukę w zabezpieczeniach](https://gitlab.com/E-ForgeDev/e-os/-/blob/main/SECURITY.md) · MIT, jak upstream · Rozwijane na GitLabie, kopia na GitHubie
