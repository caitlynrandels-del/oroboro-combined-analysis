# Oroboro combined analysis

**Scope note: speculative computational modeling only. No clinical claims and no medical advice.** Herb, mineral, "predator" and "exit" entries are model inputs set by assumption, not recommendations. The numbers describe how the model behaves under those assumptions.

## What this is

A combined write-up of every metastasis run in this testbed, checked against the source files. It covers the original 5-cancer table, prevention and data-grounded reruns, multi-database versions, the wall and inverse (backwards) work, the forward combined run and predator stage, the exit-seeking scenario, and the patient-data comparison. A new Universal Decomposition calculation on the predator-stage tanks is included.

The original models, parameters and earlier results were not changed for this analysis. The predator decomposition was computed read-only from an existing run file.

## How to read it

1. `COMBINED_ANALYSIS.md` — the full write-up (bottom line, every run at a glance, hold-versus-clear, timing, patient-data check, decomposition, corrections found while checking, and caveats).
2. `COMBINED_ANALYSIS.html` — the same write-up as HTML, which is the text source used to make the PDF.
3. `ud_predator.py` and `ud_predator.csv` — the read-only Universal Decomposition script and its 15-row output (predator-stage combinations).

A PDF of the write-up was generated locally but is not in this repository (see `SKIPPED_FILES.md`). There were no chart source files in the analysis folder.

## Important caveat on clearance gains

Clearance gains in the forward combined run rest on assumed parameters, including an assumed effect size of β = 0.15 log-units per mapped channel for the nine "stuck" candidate inputs. S* is a model construct (a polarity mesh fitted by working backwards from a "no visible colonies" target). Changing those assumptions would change the clearance numbers. See the combined analysis for the full list of assumptions and limitations.

## Related repositories

- [oroboro-forward-combined-run](https://github.com/caitlynrandels-del/oroboro-forward-combined-run)
- [oroboro-inverse-backwards-run](https://github.com/caitlynrandels-del/oroboro-inverse-backwards-run)
- [oroboro-exit-seeking-scenario](https://github.com/caitlynrandels-del/oroboro-exit-seeking-scenario)
- [oroboro-patient-specific-msk-met](https://github.com/caitlynrandels-del/oroboro-patient-specific-msk-met)
- [oroboro-launcher](https://github.com/caitlynrandels-del/oroboro-launcher)

## License and data

Code and write-ups are shared for review. No third-party patient data are in this repository. No private conversation transcript or personal notes are included.

## Copyright / License
Copyright (c) 2026 Caitlyn Connor Randels. All rights reserved.

Viewing and interacting with the site at https://ccrandels.com/ is permitted. Copying, modifying, redistributing, or reusing the code, design, data, or concepts (including Oroboro, Orb logic, Unified System, and RMF) without written permission is prohibited.
