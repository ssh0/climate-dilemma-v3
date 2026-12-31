# SNS / Show HN 投稿ドラフト（`ssh0` 名義）

## 1. 日本語 X / SNS 3連投稿スレッド

**1/3（フック）**
> 「強い炭素国境調整だけ」「防災だけ」「今すぐ排出ゼロ」は、なぜ思った通りに効かないのか？
>
> 10ストックの行動ゲーム理論×システムダイナミクスをブラウザでそのまま遊べる **『温暖化対策「二重の罠」v3.2』** を作りました（登録不要・無料・スマホOK）。
> 👉 https://ssh0.github.io/climate-dilemma-v3/
> *(添付: `case-022` または `cbamLow` の診断PNGカード)*

**2/3（発見・正直な数値）**
> 裏側は一次データ（1990–2015学習）で検証済み：
> ・期間外検証（2016–2024）9/9 全勝
> ・CO₂気候感度 3.03℃ / FaIR-lite 2100年差 ≤ 0.050℃
> ・XMILE公式実行と 690,704セルで誤差 ≤ 5.00e-12
> ※ 費用・公平性は文献仮定（exploratory）、CDR未実装で単一の正解は出しません。

**3/3（参加・展開）**
> 「4役交渉ロールプレイ」タブ＋A4印刷用30分進行表つきなので、授業・ゼミ・企業研修でそのまま使えます。
>
> 技術編（Qiita）: *(URL追記)*
> やさしい解説（note）: *(URL追記)*
> GitHub（MIT / CC BY 4.0）: https://github.com/ssh0/climate-dilemma-v3

---

## 2. Hacker News — `Show HN` Draft

- **Title**: `Show HN: Climate Twin-Trap – A playable BGT×SD climate simulator (XMILE parity 5e-12)`
- **URL**: `https://ssh0.github.io/climate-dilemma-v3/?lang=en`
- **First Comment**:
  > Hi HN, I'm `ssh0`. I don't have policy leverage, so I built a zero-dependency, bilingual interactive simulator to let people test common climate policy myths directly—and inspect every assumption and limitation underneath.
  >
  > **What you can try (3 modes):**
  > 1. **3-Min Dilemma Challenge**: Hit 4 simultaneous goals (2100 warming ≤ +2.45℃, felt damage, North–South burden equity, cumulative cost) and export a 1200×630 PNG card or shareable query URL.
  > 2. **4-Actor Negotiation**: Split the 5 levers across Global North, Global South, Industry, and Finance/Resilience Ministry. Strong CBAM without revenue transfer triggers a Global South veto (53/100); 50% transfer drops burden ratio from 1.34 to 1.03.
  > 3. **5 Myth-Busters**: Including instant all-GHG zero emissions peaking at +1.62℃ (2029.8) due to aerosol desulfurization unmasking and deep-ocean inertia.
  >
  > **Model & honest caveats (`exploratory`):**
  > - 10-stock Behavioral Game Theory × System Dynamics (`climate_v3.xmile` included), calibrated strictly on 1990–2015.
  > - Beats both linear and 2015-fixed naive baselines on 9/9 annual OOS series (2016–2024). `ecs_co2 = 3.03℃`, FaIR-lite 2100 gap ≤ 0.050℃, JS-vs-XMILE max error `5.00e-12` across 49×881×16 cells.
  > - Caveats: cost/equity weights are literature-anchored stylized assumptions; carbon-price OOS correlation is weak (`r=+0.055`, EU-ETS MSR spikes unmodeled); no CDR modeled (`<1.5℃` is 0% at MACC=6.5); actor scores are pedagogical indices, not empirical utilities.
  >
  > Repo (MIT / CC BY 4.0) & reproducible scripts: https://github.com/ssh0/climate-dilemma-v3 — critique and PRs welcome!

---

## 3. `explorabl.es` / Reddit (`r/systemdynamics`, `r/climatescience`) Short Pitch

> **Climate Twin-Trap v3.2** is a zero-CDN, bilingual (JA/EN) explorable explanation coupling two-level behavioral games (countries + firms) with a 10-stock physical climate model. Includes a 3-min challenge, a 30-min 4-actor negotiation run-sheet, 5 one-click myth checks, full XMILE source, and honest OOS 9/9 validation (`exploratory`). Play: https://ssh0.github.io/climate-dilemma-v3/?lang=en
