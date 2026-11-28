# Response to the November 28 review notes

The owner supplied *Review Notes and Fix List: su2-wedge-research* on November 28, 2026. This page records the changes and the evidence. The notes report an external Linux test run and an independent remeasurement of saved fields. Their raw execution files were not supplied, so those are attributed review reports, not new runs performed here. Formal peer review is not claimed.

| Item | Status | What changed and how to check |
|---|---|---|
| 1. Hash list | Fixed for current release; history explained | New relative-path [input list](../integrity/input_files.sha256), separate [baseline flow list](../integrity/baseline_flows.sha256), and [checker](../scripts/check_hashes.py). The [historical audit](../results/review/historical_hash_audit.json) matched all 17 old entries to the original workspace. All three config changes were first-comment-only. Read [integrity notes](../integrity/README.md). |
| 2. License | Fixed; owner chose terms | [MIT](../LICENSE) for original code and [CC BY 4.0](../LICENSE-CONTENT.md) for original text, figures and data. Third-party terms remain separate. |
| 3. Introduction and literature review | Added | The [paper](../paper/research-draft.md) has both sections. The [reading record](REFERENCES.md) gives authors, dates, titles, links, sections consulted and access limitations for the tutorial, NACA report, textbook section and three journal articles. |
| 4. Shock detector labels | Fixed | Paper and [detector CSV](../datasets/v12-checklist/detector_comparison.csv) label pressure crossing **numerically supported** and gradient methods **unresolved**. The paper explains theory dependence. The midpoint absolute error does decrease, but its signed error crosses zero; the refined error is non-monotonic. Both facts are retained. |
| 5. Box errors and error ratios | Fixed | README and paper show fine-mesh main and alternate boxes side by side. The paper includes [error ratios](../results/review/error_ratios.csv) and states they are not an observed order of accuracy. Full [box values](../results/review/box_comparison.csv) are retained. |
| 6. Stale text | Fixed in current source | Updated mesh docstring and dependency comment. A search of current source finds neither old phrase. The recovered `archive/starter/` is historical and deliberately retains its original-stage wording. |
| 7. Independent analytical test | Passed | [64 cases](../tests/test_independent_shock.py): Mach 1.2–8, gamma 1.4, eight turning fractions from 5% to 99.99% of an independently found maximum. Conservation, velocity turning, weak-branch state and detached rejection are checked. The old rounded-value test remains. |
| 8. Independent CFD repeat | Protocol ready; actual repeat open | [One-page instructions and result table](INDEPENDENT_REPEAT.md) include machine, versions, threads and comparison fields. No second-computer SU2 run is claimed and no message was sent to another person. |

## Verification in this update

- **85 tests passed:** original 18, 64 parameterized analytical cases, two file-integrity tests and one run-metadata test. See [pytest.log](../results/review/pytest.log).
- A fresh local Git clone passed all 45 current-input and three baseline-flow fingerprints. See [fresh_clone_check.log](../results/review/fresh_clone_check.log). This checks portable file paths and exact bytes; it is not a second-computer CFD repeat.
- The initial run-metadata test stub also intercepted Python's OS lookup and failed. It was fixed to isolate that lookup; [the failed attempt](../results/review/test_attempt1.log) is retained. This was a test-fixture problem, not a failed CFD run.
- Regenerated detector results match the original numerical columns; only evidence labels were added. [Regeneration log](../results/review/detector_regeneration.log).
- Reviewed error tables are rebuilt from saved measurements with `python -m scripts.review_tables`.
- The primary runner now records exact solver arguments, working folder, thread environment, OS, CPU, Python and executable fingerprint. This applies to future runs. Old run metadata was not invented retroactively.
- Source paths in public logs are anonymized. Original private logs are retained locally. Baseline solver fields and measurements are unchanged.

## What stays open

The actual three-mesh repeat by another person, formal technical review, and stable detector-independent shock-angle evidence remain open. Extra mesh levels and new Mach/near-limit CFD cases were optional suggestions; they were not run for this review release. The near-limit cases in the new tests are analytical checks only.

The [residual explanation](RESULTS.md) already states that a small residual does not prove the mesh is fine enough. The paper now also separates the large local error-reduction ratios from a defensible order of accuracy.
