# Oroboro metastasis testbed: every run, analysed together

*Speculative computer modelling only. No clinical claims and no medical advice. Herb, mineral, "predator" and "exit" entries are model inputs set by assumption, not recommendations. Every number below was read from a file on the box, and the file is named beside it. Written Friday 4 December 2026 (Mountain Time).*

All source paths are under `/workspace/`. "pts" means percentage points. Brackets are 95% confidence ranges (the range the true model value very likely sits in, given how many runs were done).

---

## 1. Bottom line

Across about 15 metastasis runs (more than 8 million simulated runs or "tanks" when you add up the counts each run reports), one picture keeps coming back. **Stopping visible tumours is much easier than removing sleeping (dormant) cells.** Anything that only *holds* cells – the S\* hold rule, a strong dormancy hold, a growth barrier, the sponge – drives visible tumours down while the hidden reservoir stays put or grows ("contain"). The settings that actually *clear* tanks either cut the supply of cells (less shedding) or actively remove held cells. In the 3D model the strongest clearance came from the nine "stuck" candidate inputs, under one assumed effect size. With S\* added on top, visible colonies stayed at 0% and fully cleared tanks rose from 52.76% to 75.30%. **Earlier is better** in every run except one: a predator that decays had to be released late to work. The model reproduces each cancer type's *overall* organ pattern, which it was fitted to. It misses how many organs a patient has, which organs go together, which organ comes first, and the 59.4% of real metastatic patients with a site the model doesn't have. Dormancy cannot be checked against patient data at all. So the hold-versus-clear story is a statement about how the model behaves, and most effect sizes rest on assumed numbers.

---

## 2. Every run at a glance

| # | Run (folder) | Question | Design and N | Key result [95% CI] | Status | Source |
|---|---|---|---|---|---|---|
| 1 | Original 5-cancer table (`oroboro-metastasis-sim`) | Does the paper's table reproduce, and is it typical? | Repo code rerun on seeds 17/42/99/123/77; 1,000 seeds × 5 cancers robustness; ±20% on 10 knobs (400 seed-sets each) | All 25 table numbers reproduced exactly. But an exact row match happens in ≤1% of other seeds. Pooled clearance of disseminated events 72.2%, colonization in 34.5% of runs, 98.0% of colonizations in the preferred organ. | Done | `oroboro-metastasis-sim/ITERATION_LOG.md`, `results_robustness.json` |
| 2 | Prevention-variable sim, hand-set (`oroboro-prevention-sim`; paper v1–v3) | Which dials stop tumours and clear sleeping cells? | 484 conditions × 2,500 runs = 1,210,000 runs, 5 cancers, 8 dials + timing | Baseline: ~240 cells shed, 94.5% cleared, 10.38 dormant left, P(overt) 0.217, P(eliminated) 0.000. Checkpoint 0.65→0.85: 0.6% → 86% clean. Bundle from month 1: 87.4% clean; from month 108: 0%. | Done | `oroboro-prevention-sim/README_PLAIN.md`; `oroboro-datagrounded-sim/RESULTS_SUMMARY.md` §2, §5 |
| 3 | Data-grounded rerun (`oroboro-datagrounded-sim`; paper v4) | Same experiments with dials fitted to public data (MSK-MET, SEER and similar registries, lab studies) | Same 1,210,000 runs, `params_calibrated.json` | 2.554 cells shed, 52.4% cleared, P(overt) 0.195 [0.180–0.211], P(any dormant) 0.272 [0.255–0.289], P(eliminated) 0.600. Checkpoint 0.80 → 96.8% fully clear. | Done | `oroboro-datagrounded-sim/RESULTS_SUMMARY.md` §2–3 |
| 4 | Multi-database v3 with sponge (`oroboro-multidb-sim-v3`) | More data sources, a "sponge" holding area, optional layers | About 1.36 M simulated patients + 14 fits | Sponge on vs off: P(overt) 13.5% [12.8–14.2] vs 17.1% [16.4–17.9]; hidden reservoir 32.4% vs 21.7%; sponge "ceiling" about 73–76% cleared. Ever-dormant 37.8% vs 36.1% target. | Done | `oroboro-multidb-sim-v3/README_PLAIN.md` |
| 5 | Multi-database v4 at equal precision (`oroboro-multidb-sim-v4`; paper v5) | Same questions, every key comparison pinned to ±1 pt | 3.82 M runs, 399/399 adaptive conditions met precision | Paired sponge ON−OFF: P(overt) −0.039 [−0.044, −0.034]; reservoir +0.108; eliminated −0.071. Ceiling ON 0.72–0.76 vs OFF 0.86–1.00. All 16 fits byte-identical to v3. | Done | `oroboro-multidb-sim-v4/RESULTS_SUMMARY.md` |
| 6 | Simultaneous "fish tank" ecosystem (`oroboro-metastasis-ecosystem`) | Was v3/v4 a conveyor belt, and does a simultaneous 3D tank change the answers? | 27 arm-conditions, 187,200 tanks | v3/v4 were sequential. Full tank P(overt) 0.269 [0.260–0.278] vs v4 0.172. The whole rise comes from "seed-wave" shocks (+0.120 [+0.112, +0.128]); without them 0.149. Sponge effect amplified: −0.112. | Done | `oroboro-metastasis-ecosystem/RESULTS_SUMMARY.md` §4 |
| 7 | Bio-grounded 3D ecosystem (`oroboro-metastasis-ecosystem-bio`) | Do real organ properties (oxygen, blood flow, mass, capillaries) and a cilia carpet change outcomes? | 34 arms, 242,000 tanks, 24³ grid, 7 organs | Rates unchanged (paired Δ −0.004 to 0.000); *where* changed; fit loss 12.93 vs 11.40 (schematic), 6.10 (v4). Carpet + strings: overt −0.029 [−0.033, −0.025]. "Active" dormant cells turn overt 0.045/month vs 0.006 for "quiet" ones. | Done | `oroboro-metastasis-ecosystem-bio/RESULTS_SUMMARY.md` |
| 8 | Wide-variable "throw at the wall" (`oroboro-metastasis-wall`) | Which of 24 inputs (10 plant compounds, 7 minerals, 6 sky analogies, pop-up events) leave a lasting mark? | 15,000 paired tanks + MAX arm 2,000 pairs per sponge setting + ledger and timing arms | Joint mix: overt 18.96% → 13.52% (−5.44 [−5.83, −5.05] pts). All-on MAX: 24.1% → 3.2% (sponge off). Nine inputs "stuck". Largest single: Rg3 −0.044 on overt. | Done | `oroboro-metastasis-wall/RESULTS_SUMMARY.md` §2–3; `README_PLAIN.md` |
| 9 | Inverse "backwards" run (`inverse-backwards-run`) | Start from "no colonies" and solve backwards for the rule that guarantees it | Exact search over all occupancy patterns; forward check 10,000 runs; stress ladder 2,500 runs per step | S\* exists: minimum hold weight W\*/J = 9 (8.991 Levy units). 0.00% colonies [0.00–0.04%]. But 6.54 dormant cells per run stay: contains, does not clear. Residual-free = 100% only with shedding 0. | Done | `inverse-backwards-run/README_PLAIN.md`; `RESULTS_SUMMARY.md` §3, §7–8 |
| 10 | Forward combined run (`forward-combined-run`) | Put S\* and the nine stuck candidates in the same tanks. Do held cells disappear? | 10 arms × 8,000 paired tanks = 80,000 | BASE 18.73% overt / 52.76% cleared. SSTAR 0.00% / 53.77%. STUCK 4.04% / 73.60%. SSTAR_STUCK 0.00% / 75.30%. Late loop start: overt 0.60 / 6.41 / 11.44% at month 12 / 60 / 108. | Done | `forward-combined-run/README_PLAIN.md` |
| 11 | Predator stage (`forward-combined-run/PREDATOR_RESULTS.md`) | Do an assumed "engineered predator", carpet damping and related ideas clear the reservoir? | 27 arms × 3,000 paired tanks = 81,000 | Base predator: overt −2.73 pts, cleared +1.37. PRED_LATE (released month 61): overt −12.77, cleared +8.97. Damping alone makes tanks worse (global: cleared −2.33). PRED_SSTAR is still contain, not clear. | Done | `forward-combined-run/PREDATOR_RESULTS.md` §3–7 |
| 12 | Paired-difference audits (`forward-audit`, `forward-combined-audit`) | Are the forward numbers right? Did the tuned couplings hold? | Recompute from raw `FWD.pkl`; 10,000-resample bootstrap | All 119/119 paired rows match the raw tanks (tolerance 1e-15). Bootstrap agrees with the reported intervals on every "excludes zero" call. SSTAR rescued exactly the 1,498 BASE overt tanks. | Done | `forward-audit/AUDIT.md`; `forward-combined-audit/AUDIT.md` |
| 13 | MSK-MET per-patient comparison and sandbox proposals (`patient-specific-msk-met`) | How does the model compare with 11,821 real (de-identified) patients? Which data changes help? | 30,000 model runs per type vs MSK-MET; sandbox: 5 one-entry changes, paired | Organ pairs: 15/30 point the right way, 8/30 ranges overlap. First site: 5/20 overlap. 59.4% of real patients (5,894 / 9,916) have a site outside the model. Prostate 2+ organs: model 13.9% vs real 52.8%. Bone pO2 9.9: fit loss +2.951 [+0.129, +6.342] (worse). CD68: −1.168 [−3.298, +0.209] (not significant). | Done; A1–A5 not adopted | `patient-specific-msk-met/COMPARISON_REAL_VS_MODEL.md`; `MODEL_CHANGE_PROPOSALS.md`; `data/sandbox_effects.csv` |
| 14 | Exit-seeking scenario (`exit-seeking-scenario`) | Pretend cells "want out", then help them leave (sink, lanes, drain, decoy, wake-up, Q-tip swab, Among Us mechanics) | 46 arm definitions; 240 paired tanks per arm (stage 1), 160 (stage 2); precision target not reached | Sink alone: cleared +0.071 [+0.038, +0.103]. Swab: overt −0.175 [−0.234, −0.116], cleared +0.119. Swab + all Among Us: cleared +0.219. Waking cells without a sink: re-seeding 0.188 per tank. S\* lock: contain, not clear. | Done (wide ranges) | `exit-seeking-scenario/RESULTS_SUMMARY.md`; `COMPARISON.md` |
| 15 | Speed audit (`speed-audit`) | Where did compute time go? | Read-only profiling on copies | Cilia carpet ≈60% of compute. Caching it gives 2.4× (2.8× predator), bit-identical. Safety checks ≈4%. SSTAR_W8.9 duplicated SSTAR (10% of the main run). | Done; cache not adopted | `speed-audit/README_PLAIN.md` |
| — | Epilepsy / psilocin (separate architecture) | See section 10 | 117 conditions, 1.13 M person-runs | Seizure-free 0.714 [0.705, 0.723]; 5 of 9 targets in band | Done | `oroboro-epilepsy-sim/RESULTS_SUMMARY.md` |

---

## 3. Cross-run synthesis

### What holds in every run
- **Hold is not clear.** Hand-set run: a dormancy hold ≥0.94 plus a barrier puts "any tumour" under 1%, but ~10.6 sleeping cells remain (`oroboro-prevention-sim/README_PLAIN.md`). Calibrated run: at a complete hold, overt is 0 and P(dormant) rises to 0.368 (`oroboro-datagrounded-sim/RESULTS_SUMMARY.md` §3). Sponge: fewer visible tumours, more hidden cells, in v3, v4 and both 3D tanks. S\*: overt to 0, dormant per tank up 0.917 → 1.058 (`forward-combined-run/README_PLAIN.md`). Exit-seeking WRONGWAY and predator SSTAR_L show the same pattern.
- **Cell supply dominates.** Cutting shedding meets the clearance target as a single dial in both cascade runs. In the 3D tank, seed waves alone explain the jump from 0.172 to 0.269 (`oroboro-metastasis-ecosystem/RESULTS_SUMMARY.md` §4). Residual-free = 100% needs shedding = 0 (`inverse-backwards-run/RESULTS_SUMMARY.md` §7).
- **Earlier start is better.** Hand-set bundle: 87.4% → 0% clean from month 1 → 108. Calibrated: 99.6% → 69.8%. Inverse loop start at month 12 / 60 / 108: 0.10% / 2.42% / 7.54% colonies. Forward LATE: 0.60% / 6.41% / 11.44%. Wall timing: −14.2 pts present for all 120 months vs −2.7 pts in only the last 24. Sources are in section 4.
- **The checkpoint (salience gate) is the sharpest single cascade dial**: hand-set and calibrated alike (`oroboro-datagrounded-sim/RESULTS_SUMMARY.md` §6). In the 3D tank, gate-only at 0.65 does almost nothing (GATE_ONLY overt −0.41 [−0.89, +0.07], `forward-combined-run/README_PLAIN.md`). That is not a conflict: GATE_ONLY pins the gate at its normal value, it doesn't raise it.
- **Cancer-type ranking stays Lung > Colorectal > Melanoma > ER+ Breast > Prostate** in v3, v4 and every ecosystem arm (`oroboro-multidb-sim-v4/RESULTS_SUMMARY.md`; `oroboro-metastasis-ecosystem/RESULTS_SUMMARY.md` §4.9).
- **Bookkeeping always balances**: 0 reconciliation failures in every run (for example 22.46 M checks in the ecosystem, 29.04 M in bio, 9.6 M in forward, 9.72 M in predator).

### What conflicts, and why
| Conflict | Explanation | Sources |
|---|---|---|
| AU_MEETING overt −0.075 (README_PLAIN) vs −0.056 (RESULTS_SUMMARY) | Different reference arm: −0.075 is vs BASE_L, −0.056 is vs the drive-only control CTRL_NOEXIT. Both are right. | `exit-seeking-scenario/COMPARISON.md` lines 169, 200 |
| "Hardest" cancer: prostate (hand-set, P(overt) 0.396) vs lowest (calibrated, 0.048); lung highest (0.340) | Calibration fitted the reawakening rate to real incidence. A consequence of the targets, not a new mechanism. | `oroboro-datagrounded-sim/RESULTS_SUMMARY.md` §6 |
| Overt tumours in preferred organ: 94.7% (hand-set) vs 37% (calibrated) | Fitted non-preferred organs (0.68–0.93) are nearly as welcoming as the preferred one | same, §6 |
| "Moderate 4–6-dial bundles fail" (hand-set) vs "often succeed" (calibrated) | Calibrated start point is already 60% eliminated | same, §4 |
| Dormant-cell clean-up meets the target (hand-set ×100) vs never (calibrated) | Calibrated circulating cells persist and bypass that dial | same, §3, §6 |
| Sponge cuts overt by 3.9 pts (v4) vs 11.2 pts (full 3D tank) | Seed waves add cells that the sponge partly soaks up; without waves it is −6.1 pts | `oroboro-metastasis-ecosystem/RESULTS_SUMMARY.md` §4.7 |
| Sponge filling "changes nothing" (v3) vs small effects ≤0.012 (v4) | v4 used 3–13× more seeds and detected the small effect | `oroboro-multidb-sim-v4/RESULTS_SUMMARY.md` |
| All-layers penalty with sponge off: not significant (v3) vs significant +2.24 [0.33–4.28] (v4) | Precision again; ECM layer drives it | same |
| Ceiling with sponge off: 97–100% (v3 README) vs 86–100% (v4) | v4 range covers a wider set of levers at equal precision | `oroboro-multidb-sim-v3/README_PLAIN.md`; `oroboro-multidb-sim-v4/README_PLAIN.md` |
| Late-start leak: native-mesh inverse (0.10 / 2.42 / 7.54%) vs 3D forward (0.60 / 6.41 / 11.44%) | Different engines and baselines (native polarity-mesh model vs 3D ecosystem with 18.73% baseline overt) | `inverse-backwards-run/README_PLAIN.md`; `forward-combined-run/README_PLAIN.md` |
| Predator works better *late* (PRED_LATE) while everything else works better early | The predator population decays before many targets exist (end-of-run population ≈0.006). Releasing it after an archive forms gives it something to act on. | `forward-combined-run/PREDATOR_RESULTS.md` §9 |
| SSTAR − BASE overt −24.6 pts (MSK sandbox) vs −18.73 pts (full run) | Sandbox block is sponge off, 100 seeds per type (500 tanks), a subset with more overt tanks | `patient-specific-msk-met/MODEL_CHANGE_PROPOSALS.md` Part B |
| SSTAR × STUCK interaction on fully cleared: "not significant" (launcher knowledge file) vs "CI just excludes 0" (MSK C3) | +0.69 [+0.06, +1.32]: the range excludes 0 but the two seed halves disagree, so it is significant but not "stuck" | `forward-combined-run/README_PLAIN.md`; `patient-specific-msk-met/MODEL_CHANGE_PROPOSALS.md` C3; `oroboro-launcher/knowledge/universal_decomposition.md` |
| Hand-set P(overt) 21.7% with CI 20.1–23.4% (paper v1) vs 20.2–23.4% (paper v3) | Different interval methods (Wilson vs cluster bootstrap) | `github-staging/metastatic-cascade-analysis/papers/v1`, `v3` |
| "About 8×" (bio README) vs "7.5×" (bio paper) for active → overt | 0.045 / 0.006 = 7.5; the README rounded | `oroboro-metastasis-ecosystem-bio/RESULTS_SUMMARY.md` §7 |
| AU_ALL fully-cleared R(I) −0.087 (COMPARISON) vs −0.088 (RESULTS_SUMMARY) | CSV value is −0.0875; rounding only | `exit-seeking-scenario/data/analysis/S2_decomposition.csv` |

### How parameter changes between versions explain the differences
1. **Hand-set → calibrated (runs 2 → 3).** Shedding fell from ~240 to 2.554 cells per run to match bone-marrow dormant-cell data. That single change turned "a reservoir in every run" into "60% of runs already clear", and most of the conclusions that shifted follow from it (`oroboro-datagrounded-sim/RESULTS_SUMMARY.md` §6).
2. **Calibrated → v3/v4.** Patients were allowed to differ in how much they shed. That fixed the ever-dormant miss (28.5% → 37.8% vs a 36.1% target); without it the fit was about 6× worse (`oroboro-multidb-sim-v3/README_PLAIN.md`). Side effect: ~58% of tanks shed nothing in 10 years, which is why seed waves matter so much later (`oroboro-metastasis-ecosystem/RESULTS_SUMMARY.md` §4.4).
3. **v4 → 3D tank.** Simultaneous updating alone lowered overt slightly (−0.005), through a single "novelty" input. Seed waves raised it (+0.120). Joint jiggling of parameters and update order did almost nothing.
4. **Schematic → bio organs.** Same rates, different organs: colorectal better, breast and prostate worse; a_perm = 0 fitted best held-out (`oroboro-metastasis-ecosystem-bio/RESULTS_SUMMARY.md` §2–4).
5. **Wall → forward.** The nine stuck inputs were picked from the wall run and reused at full dose. Their forward effect is therefore not an independent estimate (`forward-combined-run/README_PLAIN.md`, caveats).

---

## 4. Contain versus clear, and timing

### The forward combined run (8,000 paired tanks per arm)
| Arm | Overt colony | Fully cleared | Reservoir left | Dormant / tank |
|---|---|---|---|---|
| BASE | 18.73% [17.89, 19.59] | 52.76% [51.67, 53.85] | 43.43% | 0.917 |
| SSTAR (hold from month 1) | 0.00% [0.00, 0.05] | 53.77% [52.68, 54.87] | 46.23% | 1.058 |
| STUCK (nine candidates) | 4.04% [3.63, 4.49] | 73.60% [72.62, 74.55] | 24.77% | 0.150 |
| SSTAR_STUCK | 0.00% [0.00, 0.05] | 75.30% [74.34, 76.23] | 24.70% | 0.139 |
| LATE_12 | 0.60% [0.45, 0.79] | 53.67% | 46.25% | 1.065 |
| LATE_60 | 6.41% [5.90, 6.97] | 53.39% | 46.05% | 1.116 |
| LATE_108 | 11.44% [10.76, 12.15] | 53.16% | 45.51% | 1.068 |
| GATE_ONLY | 18.31% | 52.65% | 43.19% | 0.882 |
| RIM_STATIC | 12.84% | 53.14% | 45.20% | 1.020 |

Source: `forward-combined-run/README_PLAIN.md` (results table). SSTAR_W8.9 was identical to SSTAR in every tank.

**What it means in plain words**
- **S\* contains.** It stops every visible colony: all 1,498 BASE overt tanks went to none, and no tank gained one. Fully cleared tanks rose only +1.01 [+0.51, +1.51] pts, and sleeping cells went *up* +0.142 per tank (`forward-audit/AUDIT.md`).
- **STUCK clears.** Overt −14.69 [−15.47, −13.90] pts, fully cleared +20.84 [+19.94, +21.74] pts, dormant −0.766. It does not reach zero overt.
- **Together they cover each other's gap.** Overt stays at 0 and fully cleared rises +22.54 [+21.59, +23.48] pts, the strongest clearance in the run. Adding the candidates on top of S\* is what turns containment into clearance: +21.52 pts vs SSTAR alone.
- **Second arrivals** (a cell landing where one already sat): 43.37% later colonized on BASE, 0% under SSTAR and SSTAR_STUCK, 13.33% under STUCK.
- **Late start leaks** mostly through colonies that formed before the hold switched on. Of LATE_108's overt tanks, 909 had their first colony before month 108 and only 6 after.
- **Sponge off sharpens it**: SSTAR_STUCK 90.18% fully cleared vs BASE 62.78%.

### The same story elsewhere
| Run | Contain-type setting | Clear-type setting | Source |
|---|---|---|---|
| Hand-set cascade | Dormancy hold ≥0.94 or barrier +0.5: tumours <1%, ~10.6 sleeping cells left | Shedding ×0.01, organ welcome ×0.2, checkpoint 0.875–0.90, clean-up ×100: ≥94% fully clean | `oroboro-prevention-sim/README_PLAIN.md` |
| Calibrated cascade | Full hold: overt 0, P(dormant) 0.368 | Checkpoint 0.80: 96.8% clean; shedding ×0.10 | `oroboro-datagrounded-sim/RESULTS_SUMMARY.md` §3 |
| v3/v4 sponge | Sponge: overt −3.9 pts, reservoir +10.8 pts, eliminated −7.1 pts | Only less shedding or destroying held cells gets past the 72–76% ceiling | `oroboro-multidb-sim-v4/RESULTS_SUMMARY.md`; `oroboro-multidb-sim-v3/README_PLAIN.md` |
| Inverse | S\*: 0 colonies, 6.54 dormant per run | Residual-free 100% only at shedding 0; 97.80% at shedding ×0.05 with stronger clearance | `inverse-backwards-run/RESULTS_SUMMARY.md` §7 |
| Wall | Mistletoe showed the "hide" pattern; EGCG cut tumours, left the reserve | Rg3, artemisinin, curcumin, astragalus, Mn "purge" | `oroboro-metastasis-wall/README_PLAIN.md` |
| Predator | SSTAR_L, PRED_SSTAR, PRED_CARPET_GL | PRED_LATE (+8.97 pts cleared); PRED_CUBBY +2.50 | `forward-combined-run/PREDATOR_RESULTS.md` |
| Exit-seeking | WRONGWAY (S\* lock): overt −0.167, cleared +0.029 n.s. | FULL: cleared +0.104; swab +0.119; swab + all AU +0.219 | `exit-seeking-scenario/RESULTS_SUMMARY.md` |

### Timing: early vs late start
| Run | Month 1 (or full time) | Mid | Late | Source |
|---|---|---|---|---|
| Hand-set bundle, P(eliminated) | 0.874 | 0.404 (month 60) | 0.000 (month 108) | `oroboro-datagrounded-sim/RESULTS_SUMMARY.md` §5 |
| Calibrated bundle, P(eliminated) | 0.996 | 0.909 (month 60) | 0.698 (month 108) | same |
| Inverse loop, P(any colony) | 0% (month 1) | 2.42% (month 60) | 7.54% (month 108) | `inverse-backwards-run/README_PLAIN.md` |
| Forward S\* loop, P(overt) | 0.00% (month 1) | 6.41% (month 60) | 11.44% (month 108) | `forward-combined-run/README_PLAIN.md` |
| Wall blockers, overt change | −14.2 pts (all 120 months) | — | −2.7 pts (last 24 months only) | `oroboro-metastasis-wall/README_PLAIN.md` |
| v3 anti-dormancy, clearance lost from month 1 to 108 | sponge off −7.7 pts | — | sponge on −1.9 pts | `oroboro-multidb-sim-v3/README_PLAIN.md` |
| Predator | PRED from month 1: overt −2.73 | — | PRED_LATE from month 61: overt −12.77 (the exception) | `forward-combined-run/PREDATOR_RESULTS.md` §4 |

---

## 5. Where the model disagrees with real patients, and what that limits

Source: `patient-specific-msk-met/COMPARISON_REAL_VS_MODEL.md` (MSK-MET, 25,775 de-identified patients; 11,821 in the model's five types).

- **Matches (expected, because it was fitted):** each type's overall organ profile, TVD (a 0–1 "how different are two mixes" score) 0.04–0.07.
- **Number of organs:** prostate 2+ organs model 13.9% [12.3, 15.7] vs real 52.8% [50.2, 55.5]; ranges overlap in only 5 of 20 rows. The v4 fit already showed this (z −7.1 and −4.4).
- **Which organs go together:** only 15 of 30 organ pairs point the same way, and 8 of 30 ranges overlap. In real melanoma, skin metastasis goes *against* visceral sites (skin|lung OR 0.32). This is the model's weakest point.
- **First site:** 5 of 20 ranges overlap. Colorectal liver-first: real 61.7% vs model 38.6%. ER+ breast bone-first: 59.6% vs 42.5%.
- **Missing sites:** 59.4% of real metastatic patients (5,894 of 9,916) have at least one site the model lacks (pleura, adrenal, distant lymph nodes, bowel and others); 9.2% have only such sites.
- **Patient differences are real:** 50 tumour-genetics features shift organ involvement after adjusting for burden. The model uses one setting per cancer type, so it can't show any of this (`patient-specific-msk-met/README_PLAIN.md`).
- **Mouse vs patient:** MetMap mouse data rank lung first for every type. Forcing that ranking made the fit about 7× worse (`oroboro-multidb-sim-v3/README_PLAIN.md`).
- **Bio grounding didn't help the held-out test:** first-site TVD 0.215 (bio) vs 0.143 (schematic) and 0.140 (v4) (`oroboro-metastasis-ecosystem-bio/RESULTS_SUMMARY.md` §4).

**What this limits.** The type-level rates and the hold/clear contrasts are statements about the model. Anything about *how many* organs, *which combination*, or *which first* is not reliable yet. Dormancy, the sponge, S\*, Levy weights and cilia have no counterpart in MSK-MET, so **the S\* result cannot be checked against these patients** (`patient-specific-msk-met/MODEL_CHANGE_PROPOSALS.md` Part A). Reassuringly, data-driven physiology changes moved the SSTAR/STUCK differences by at most 1.6 pts.

---

## 6. What is measured versus assumed

**Grounded in public data**
- Organ-involvement shares and first sites: MSK-MET (`oroboro-datagrounded-sim/CALIBRATION.md`; `patient-specific-msk-met/SOURCES.md`).
- Incidence targets: registries and published follow-up. Breast bone-marrow dormant-cell prevalence: 30.4% vs 30.6% target. Circulation loss and ever-dormant fraction: lab studies (paper v4 abstract; `oroboro-datagrounded-sim/CALIBRATION.md`).
- Organ physiology (oxygen, blood flow, mass, capillary type, stiffness) and circulation order (`oroboro-metastasis-ecosystem-bio/SOURCES.md`, ICRP 89).
- Cilia beat frequencies: lung 14.2 ± 1.3 Hz; brain 36.4 Hz is a rodent proxy (`oroboro-metastasis-ecosystem-bio/RESULTS_SUMMARY.md` §6).
- Immune RNA from the Human Protein Atlas (sandbox only).

**Assumed (the result shows how the assumption travels, not a real size)**
- **β = 0.15 log-units per mapped channel at full dose** for every wall and stuck candidate (×0.86 or ×1.16); directions read from study summaries (`oroboro-metastasis-wall/MAPPING.md` line 47). The STUCK and SSTAR_STUCK clearance gains rest on this.
- S\*, the polarity mesh (79 nodes, 149 edges in the 7-organ port), hold weight W\*/J = 9 and the closed loop: new schematic mechanisms (`inverse-backwards-run/RESULTS_SUMMARY.md` §9; `forward-combined-run/README_PLAIN.md`).
- Sponge size and behaviour, all optional layers, shocks, homing, the carpet's strings and tethers.
- All predator, damping, alarm, decoy, starvation and photothermal parameters (`forward-combined-run/PREDATOR_RESULTS.md` §1).
- All exit-seeking parameters, including the swab rule (dislodge = coverage × exp(−1.5 × adhesion), capture 0.7) (`exit-seeking-scenario/ASSUMPTIONS.md`).
- Hand-set rates in run 2; the checkpoint and barrier settings everywhere; the Levy weights.
- Dormancy entry, depth, wake and clearance rates: not identifiable from any public data used.
- Nine bio couplings: free, tuned, not measured. The tuned fit was noisy (training blocks 8.9 vs 11.8) (`oroboro-metastasis-ecosystem-bio/RESULTS_SUMMARY.md` §2).

**Exact by construction (maths, not biology)**
- Zero colonies under S\* at W/J ≥ 9 with the loop from month 1, proven by checking every occupancy pattern (`inverse-backwards-run/RESULTS_SUMMARY.md` §3).

---

## 7. Universal Decomposition view

Definition (`oroboro-launcher/knowledge/universal_decomposition.md`): R(C) = Σ R(Ci) + R(I) exactly. Here R(I) = R(A+B) − R(A) − R(B) + R(BASE), on paired tanks. The identity always holds because R(I) is what's left over. The useful part is how big R(I) is.

| Combination | Outcome | Whole | Part A | Part B | R(I) [95% CI] | Parts + R(I) = whole? | Source |
|---|---|---|---|---|---|---|---|
| SSTAR + STUCK (8,000 tanks) | overt (pts) | −18.73 | SSTAR −18.73 | STUCK −14.69 | +14.69 [+13.90, +15.47] | pass | `patient-specific-msk-met/MODEL_CHANGE_PROPOSALS.md` C3 |
| SSTAR + STUCK | fully cleared (pts) | +22.54 | +1.01 | +20.84 | +0.69 [+0.06, +1.32] | pass | same |
| SSTAR + STUCK | dormant / tank | −0.778 | +0.142 | −0.766 | −0.153 [−0.186, −0.120] | pass | same |
| Bone pO2 9.9 + CD45 immune | fit loss | +3.493 | +2.951 | −0.470 | +1.013 [−0.054, +2.978] | pass | same, C1 |
| CD45 immune × STUCK | overt (pts) | −18.00 | +0.00 | −19.60 | +1.60 [+0.25, +2.95] | pass | same, C2 |
| PRED + SSTAR_L (3,000 tanks) | fully cleared (pts) | +1.47 | PRED +1.37 | SSTAR_L +1.00 | **−0.90 [−1.27, −0.53]** | pass | new: `combined-analysis/ud_predator.csv` |
| PRED + SSTAR_L | overt (pts) | −19.83 | −2.73 | −19.83 | +2.73 [+2.14, +3.33] | pass | new, same file |
| PRED + SSTAR_L | dormant / tank | +0.034 | −0.144 | +0.106 | +0.072 [+0.041, +0.103] | pass | new, same file |
| PRED + global damping | dormant / tank | −0.012 | −0.144 | +0.167 | −0.036 [−0.057, −0.014] | pass | new, same file |
| PRED + decoy | overt (pts) | −3.13 | −2.73 | +0.03 | −0.43 [−0.70, −0.16] | pass | new, same file |
| Exit E1 + E5 (sink + wake) | overt | — | — | — | −0.054 [−0.085, −0.023] | pass (70/70 stage-1 rows) | `exit-seeking-scenario/RESULTS_SUMMARY.md` |
| Exit WRONGWAY (routes + S\* lock) | fully cleared | — | — | — | −0.046 [−0.083, −0.009] | pass | same |
| Exit AU_ALL | fully cleared | +0.1375 | sum of parts +0.225 | — | −0.0875 [−0.162, −0.013] | pass (126/126 stage-2 rows) | `exit-seeking-scenario/data/analysis/S2_decomposition.csv` |
| v4 sponge gate 0 + checkpoint 0.848 (sponge on) | eliminated | 0.988 | — | — | +0.197 (CI not given in the summary) | — | `oroboro-multidb-sim-v4/RESULTS_SUMMARY.md` |

**Reading it**
- **Ceiling interactions.** When one part already reaches 0% overt, R(I) on overt is large and positive: SSTAR + STUCK +14.69, PRED + SSTAR_L +2.73. That only means "nothing left to remove", not a real clash.
- **Real cross-effects.**
  - S\* and STUCK together remove 0.153 more sleeping cells per tank than the parts predict.
  - **A predator under S\* clears 0.90 pts less than the parts add up to.** The hold keeps cells where the predator's clearance doesn't reach them as well. This is new in this analysis.
  - Exit routes compete for the same cells (negative R(I)). A sink paired with a wake-up step cancels the re-seeding the wake-up adds.
- **Near-independence.** Physiology changes on outcomes: R(I) ≈ 0 everywhere (`patient-specific-msk-met/MODEL_CHANGE_PROPOSALS.md` C1). All 70 MSK decompositions and all 196 exit-seeking rows pass the parts-sum check. The 15 new predator rows also pass (largest difference 0).

---

## 8. Limitations and what remains untested

- Effect sizes for all candidate, predator and exit inputs are assumed. The stuck list was chosen from the same wall run it is then used in.
- S\* has no biological counterpart claimed. Hop, niche repair and AdaptOrDie were not ported to the 3D run.
- Exit-seeking ranges are wide: the precision target was not reached (worst half-widths 0.047 and 0.061).
- Predator stage: organ-level, not voxel-level; its baseline (ledger on) is not the main run's BASE, so its percentages can't be subtracted from the main run's.
- Patient data can't inform dormancy. Multi-organ burden, organ pairs and missing sites are structural gaps (Proposals A2–A4).
- **"Saturates" was never tested.** Where a gain stops growing (for example the sink capture sweep, +0.067 at 0.1 to +0.096 at 0.9), the correct word is "levels off". Note: v3/v4's "saturation" experiment means the *sponge filling to its size limit*, which was tested. That is a different meaning.
- Untested: per-patient covariates (A1, A2); co-occurrence routes (A3); extra organs (A4); per-patient scoring (A5); a CD68 test with a bigger seed block and re-tuned g_imm; human (not mouse) bone-marrow oxygen with b_o2 re-tuned; lower worker counts in the speed audit; the native-mesh results inside the 3D engine with hop/repair ported.

---

## 9. Open decisions waiting for your go-ahead

1. **Carpet caching**: 2.4× faster (2.8× predator), bit-identical in the sandbox (`speed-audit/SPEEDUP_PROPOSALS.md`).
2. **Proposals A1–A5**: which to test further (`patient-specific-msk-met/MODEL_CHANGE_PROPOSALS.md`).
3. **CD68 follow-up**: the most promising data change, not yet significant.
4. **Drop the SSTAR_W8.9 arm** in future runs. It was identical to SSTAR and cost 10% of the main run.
5. **Size the last batch to the precision rule** (≈12% saved) and keep the box quiet during big runs.
6. **Wording fix**: `exit-seeking-scenario/RESULTS_SUMMARY.md` line 20 still says "it saturates". The GitHub copy of that file says the same; the published CONSOLIDATED_SUMMARY already says "levels off". Nothing was pushed in this analysis.
7. **Keep the two meanings of "carpet" separate**: the cilia carpet (a clearance lining) vs "carpet damping" (signal damping in the predator stage, which made tanks worse).

---

## 10. Separate architecture: epilepsy and psilocin (brief)

The same machinery was pointed at epilepsy: 117 conditions, 1.13 million person-runs, plus a 520,000-person no-seizure-history psilocybin cohort. MAIN seizure-free in the last 12 months was 0.714 [0.705, 0.723], and 5 of 9 public targets were in band. Missed medication was the largest driver (about +7 pts seizure-free when removed). Psilocybin effects were small under every assumed scenario, and its numbers are guesses. The psilocin "gate" note maps one mouse study (Balabandian et al. 2025, PMID 39996441), where only 3 and 5 mg/kg raised the seizure threshold. That gives a bounded window, used as a candidate gate construct, not a recommendation (`oroboro-epilepsy-sim/RESULTS_SUMMARY.md`; `README_PLAIN.md`; `GATE_NOTE.md`). It is a different model and is not combined with the metastasis results above.

---

### Run-count tally used in the bottom line
1,210,000 (run 2) + 1,210,000 (run 3) + about 1.36 M (v3) + 3.82 M (v4) + 187,200 + 242,000 + 30,000 wall tanks + 80,000 forward + 81,000 predator = about 8.2 M. This leaves out smaller arms (wall MAX and ledger, inverse checks, MSK model runs, exit-seeking), so "more than 8 million" is a floor.
