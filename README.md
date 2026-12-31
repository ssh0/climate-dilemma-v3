# Climate Twin-Trap v3.2 / 温暖化対策「二重の罠」

**Bilingual (JA/EN) interactive climate policy dilemma simulator, 4-actor negotiation game, and reproducible 10-stock Behavioral Game Theory × System Dynamics kit by `ssh0`.**

- Live Game (after GitHub Pages deploy): `https://ssh0.github.io/climate-dilemma-v3/` (add `?lang=en` for English)
- [Interactive App (`./index.html`)](./index.html) ｜ [Technical Dashboard (`./technical/`)](./technical/) ｜ [Beginner Guide (`./guide/`)](./guide/) ｜ [30-Min Workshop Sheet (`./facilitator.md`)](./facilitator.md)

## Why This Exists / 目的

Policy debates often collapse into binary fights (mitigation vs. adaptation, Global North vs. Global South, sticks vs. transfers). This **zero-dependency static web app** lets anyone move 5 levers, run a 4-actor treaty negotiation, test 5 counterintuitive myths, and inspect the exact calibrated equations and limitations underneath.

## Honest Scope & Limitations (`exploratory`)

- **Out-of-sample (2016–2024, `n=9`)**: beats both linear and 2015-fixed naive baselines on **9 / 9** annual primary series (up from `4/9` in v3.0 and `7/9` in v3.1).
- **Physics alignment**: `ecs_co2 = 3.03℃` (IPCC AR6 WG1 center `3.0℃`), FaIR-lite 2100 gap `baseline +0.050℃` / `strong_pkg +0.033℃` / `zero_ghg +0.040℃` (**all `≤ 0.050℃`**).
- **Browser-to-XMILE parity**: **49 cases × 881 steps × 16 outputs (690,704 cells)**, max error **`5.00e-12`** (`≤ 1e-6`).
- **Remaining caveats**:
  - Policy costs, adaptation spend, and North–South burden equity weights are stylized literature-anchored assumptions (`exploratory`).
  - Carbon price `P` OOS correlation is weak (`r=+0.055`; EU-ETS MSR spike timing not modeled). `E_co2` reflects the 2020 COVID shock (`r=+0.218`). ENSO variability is excluded.
  - No carbon dioxide removal (CDR) is modeled; under `MACC=6.5`, `<1.5℃` probability in `N=240` LHS is **`0.0%`**.
  - 4-actor satisfaction bars (`0–100`) are **pedagogical roleplay indices**, not empirically estimated utilities.

## Out-of-Sample Summary (Fitted Strictly on 1990–2015, `n=26`)

| Series | OOS RMSE (2016–2024) | `r` | Linear Naive | 2015-Fixed Naive |
| --- | ---: | ---: | ---: | ---: |
| `C` (CO₂ excess Gt) | `2.7531` | `+0.999` | `40.8434` | `111.0420` |
| `E_co2` (CO₂ Gt/yr) | `0.9868` | `+0.218` | `3.6842` | `1.0331` |
| `M` (CH₄ excess GtCO₂e) | `0.9147` | `+0.993` | `3.7001` | `4.4423` |
| `E_ch4` (CH₄ GtCO₂e/yr) | `0.2142` | `+0.964` | `0.2344` | `0.5222` |
| `E_n2o` (N₂O GtCO₂e/yr) | `0.0148` | `+0.971` | `0.0231` | `0.1245` |
| `H` (Warming ℃) | `0.1224` | `+0.536` | `0.1600` | `0.1622` |
| `xN` (Coverage ratio) | `0.0918` | `+0.954` | `0.0974` | `0.0949` |
| `P` (Carbon price norm) | `0.0512` | `+0.055` | `0.0738` | `0.0959` |
| `xF` (Wind+Solar share) | `0.0511` | `+0.997` | `0.0662` | `0.0594` |

## Directory Structure

- `index.html`: Bilingual flagship game (Challenge / 4-Actor Negotiation / 5 Myths / PNG card / URL state)
- `technical/`: 10-stock Japanese SFD (`model_sfd.svg`), `audit_report.md`, `validation_action_report.md`, `data_provenance.md`, `sdynamics_preview.html`
- `guide/`: Equation-free Japanese beginner guide
- `facilitator.md`: Printable A4 30-minute workshop run-sheet (JA + EN summary)
- `reproduce/`: `model_spec_v3.py`, `calib_v3.py`, `build_v3_model.py`, `run_validation_v3.py`, primary CSVs, JSON summaries, and staged `climate_v3.xmile` (`run-bf0iss0x`)
- `outreach/`: Ready-to-use GitHub Pages / `note` launch guide, Qiita draft, `note` draft, and EN/JA SNS drafts

## Quick Reproduction

```bash
# Serve locally (no external CDNs needed)
python3 -m http.server 8000

# Inspect / re-run calibration on Python (numpy + scipy required)
cd reproduce
python3 calib_v3.py
```

## License & Citation

MIT License (code & XMILE) / CC BY 4.0 (docs & figures). See [`LICENSE`](./LICENSE) and [`CITATION.cff`](./CITATION.cff). Author: **`ssh0`**.
