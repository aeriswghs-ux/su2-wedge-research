# Check file fingerprints

From the project folder, run:

```powershell
.\.venv\Scripts\python.exe -m scripts.check_hashes
```

The default list, `input_files.sha256`, covers the current `cfg/` and `meshes/` files, all current `.py` files under `scripts/`, `wedgeverify/` and `tests/`, both requirements files, `.gitattributes`, `LICENSE` and `LICENSE-CONTENT.md`. It uses relative paths. The checker prints **OK**, **MISMATCH** or **MISSING** for each entry and exits with failure when something is wrong. It hashes exact bytes. Text uses LF line endings, as required by `.gitattributes`; it does not silently ignore whitespace changes.

With the full results ZIP or repository, check the three baseline flow files too:

```powershell
.\.venv\Scripts\python.exe -m scripts.check_hashes --manifest integrity/baseline_flows.sha256
```

The setup ZIP omits these flow files. A missing-flow result in that ZIP is expected; do not call it a successful full-data check.

These lists describe the current release. They do not cover every file or prove that the calculations are correct. Each downloadable ZIP also contains `MANIFEST.sha256` for all of that ZIP's payload files. `SHA256SUMS.txt` on the release page checks the ZIP files themselves. If you deliberately edit a covered input, a mismatch is expected; keep the original manifest as a record and review the changes before creating a new release.

## Why the historical list differs

`results/raw/final_input_hashes.csv` is retained as a historical record, not the current verification list. It contains **17** rows. On November 28, all 17 recorded hashes matched the recovered original workspace files. The three current `.cfg` files differed from those originals only in the first comment; their active settings were identical. Later scripts changed, some text line endings changed, and the old `write_verified_report.py` helper was not included in the publication repository. The original helper was found locally and matched its historical hash.

The [historical audit](../results/review/historical_hash_audit.json) records original hashes and the public v1.3.0 comparison. It does not overwrite the old list or retroactively claim that current scripts generated the old solver output. The two new lists are separate so the historical evidence stays intact.
