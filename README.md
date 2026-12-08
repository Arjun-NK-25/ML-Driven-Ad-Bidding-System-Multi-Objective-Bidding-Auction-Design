# ML-Driven Ad Bidding System — Multi-Objective Bidding & Auction Design

![CI](https://github.com/Arjun-NK-25/ML-Driven-Ad-Bidding-System-Multi-Objective-Bidding-Auction-Design/actions/workflows/ci.yml/badge.svg)

End-to-end bidding platform on Databricks: trains pCTR/pCVR models over 4M simulated
auctions (12 months, with a +40% cost regime shift), optimizes bids across Clicks /
Conversions / CPA / ROAS objectives, validates with online A/B tests, and serves both
models as real-time Model Serving endpoints.

## What it does
- **Two-stage response models** (pCTR → pCVR) trained on won-auction logs only (selection-bias realism): holdout AUC 0.663 / 0.596, calibrated (predicted 3.14% vs actual 3.12% CTR), stable across the regime shift.
- **Value-based bidding**: bid = pCTR × pCVR × E[order value], with a λ-controlled family spanning clicks, conversions, CPA ($31) and ROAS (4.43x) objectives under a shared budget.
- **Offline policy replay** (months 9–11, equal budgets): ML conversion policy +67% conversions vs the fixed-bid incumbent.
- **Online A/B testing** with power analysis, SRM checks, and sequential mSPRT: the first aggressive variant was correctly caught by a CPA guardrail and NOT shipped; the guardrail-re-tuned variant (λ=462) shipped with **+187% conversions, CPA −34%, ROAS 0.50x vs 0.33x**.
- **First-price bid shading**: truthful bidding earns $0 under first-price rules; optimal shade s=0.70 restores $6.4K advertiser profit — a two-sided market view.
- **Off-policy evaluation** from censored logs: naive direct-method estimates overstate conversions ~40%; ε price-exploration in the logger collapses profit bias from −41% to −3.5%.
- **Real-time serving**: both models deployed on Model Serving (CPU, scale-to-zero), returning class probabilities at ~38 ms per request; a 64-scenario grid (4 placements × 8 campaigns × 2 devices) produces value-based bids of $1.48–$2.13, with placement × campaign differentiation and mobile (pCTR 0.160) > desktop (0.130).

## Repository contents

| Path | Description |
| --- | --- |
| `ML-Driven-Ad-Bidding-System.ipynb` | 24-cell notebook: data generation → training → policy optimization → replay → A/B → shading → OPE → serving |
| `dashboards/Ad Bidding Policy Comparison.lvdash.json` | 4-page AI/BI dashboard: policy comparison, online evaluation & robustness, mechanism design & OPE, live serving KPIs |

## Stack

Databricks (Spark, Unity Catalog, Model Serving, MLflow, AI/BI Dashboards) · scikit-learn (HistGradientBoosting + pipelines) · Python / SQL

## Getting started

1. Import `ML-Driven-Ad-Bidding-System.ipynb` into a Databricks workspace with Unity Catalog.
2. Run cells top-to-bottom — the notebook creates its own `workspace.ad_bidding` schema and result tables.
3. Import the dashboard file via **Dashboards → Create from file** to explore the governed result tables.

## Results snapshot

| Area | Key result |
| --- | --- |
| Response models | pCTR AUC 0.663 · pCVR AUC 0.596, calibrated |
| Offline replay | +67% conversions vs fixed-bid incumbent |
| Online A/B (shipped) | +187% conversions, CPA −34%, ROAS 0.50x vs 0.33x |
| Bid shading | s=0.70 → $6.4K profit vs $0 truthful under first-price |
| OPE | ε-exploration cuts profit bias −41% → −3.5% |
| Live serving | ~38 ms/request, bids $1.48–$2.13 on 64-scenario grid |

## Dashboard screenshots

Full-page captures of the 4-page AI/BI dashboard live in `docs/screenshots/`:

### Policy Comparison
![Policy Comparison](docs/screenshots/policy-comparison.png)

*Headline outcomes at a glance: +67% conversions vs the fixed-bid incumbent, −22% CPA, +187% online A/B lift for the shipped guardrail-tuned policy, and 4.43x ROAS from the target-ROAS policy. Per-policy bars compare conversions, CPA and ROAS; the table gives the full replay metrics per policy under an equal $3,701/day budget on holdout months 9–11.*

### Online Evaluation & Robustness
![Online Evaluation](docs/screenshots/online-evaluation.png)

*The two-experiment story: v1 (max-aggressive λ=5,000) failed its CPA guardrail — DO NOT SHIP despite the lift; v2 (guardrail-tuned λ=462) shipped at +187% conversions with CPA $216.77 vs $328.88 control. Charts show conversions and CPA by arm, target-ROAS monthly stability (months 9–11), and the λ trade-off scatter; the summary table carries z-scores, SRM p-values and ship decisions.*

### Mechanism Design & OPE
![Mechanism Design & OPE](docs/screenshots/mechanism-design-ope.png)

*Left: first-price bid shading — truthful bidding earns $0; shading to s≈0.70 restores ~$6.4K advertiser profit while platform revenue falls with every shade. Right: off-policy evaluation from a censored log (clearing price visible on only 35.6% of auctions) — naive and Tobit-EM direct methods overstate conversions ~+40%, and ε price-exploration in the logger collapses the profit bias from −41% to −3.5%.*

### Live Serving & Impact KPIs
![Live Serving](docs/screenshots/live-serving.png)

*Live endpoint health after the v2 probability fix: mean bid $1.85, max $2.13 across the 64-scenario smoke grid, ~38 ms average pCTR/pCVR latency. Value-based bids by placement and campaign, predicted probabilities by device (mobile pCTR 0.160 > desktop 0.130), the placement × campaign bid heatmap, and the full 64-scenario table scored through the live endpoints.*

## Results data

All governed result tables (`workspace.ad_bidding.*`) backing the dashboard are exported as CSVs in `results/`:

| File | Rows | Contents |
| --- | --- | --- |
| `policy_comparison.csv` | 5 | Offline replay metrics per policy (impressions, clicks, conversions, spend, CPA, ROAS) |
| `lambda_tradeoff.csv` | 30 | Conversions vs aggressiveness across the λ grid |
| `roas_policy_monthly.csv` | 3 | Target-ROAS policy stability by month |
| `ab_experiments.csv` | 4 | Online A/B summary (both experiments, both arms) |
| `bid_shading.csv` | 15 | Advertiser profit vs platform revenue by shade factor |
| `ope_estimates.csv` | 4 | Off-policy estimator bias vs oracle |
| `ope_exploration.csv` | 5 | OPE bias vs logger exploration ε |
| `serving_smoke.csv` | 64 | Live endpoint smoke grid (64 scenarios: probabilities, bids, latency) |
