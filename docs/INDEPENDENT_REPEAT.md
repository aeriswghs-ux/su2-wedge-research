# One-page protocol: repeat the three CFD runs

**Status: waiting for a different person and computer.** This page is ready to share; no new independent CFD run is claimed.

## Prepare

Use the [latest results release](https://github.com/aeriswghs-ux/su2-wedge-research/releases/latest). Follow [SETUP.md](SETUP.md) to install Python 3.12, the locked Python packages and SU2 8.6.0. Windows commands are below. On Linux, use the equivalent `.venv/bin/python` and your actual SU2 binary; record the build because it differs from the Windows binary.

Fill in this record before running:

| Item | Your record |
|---|---|
| Person or chosen public name | |
| Date and project release/commit | |
| Operating system and version | |
| CPU model | |
| Python version | |
| SU2 version, build and download URL | |
| Threads (use 4 for the baseline) | |

## Run from the project folder

```powershell
.\.venv\Scripts\python.exe -m scripts.check_hashes
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m scripts.run_study --su2 "C:\path\to\SU2\bin\SU2_CFD.exe" --name independent-repeat --threads 4
```

Stop and save the error if any command fails. The runner creates a new folder and refuses to overwrite an existing run. It records the solver command, thread environment, executable fingerprint, Python, OS and CPU information. Read the SU2 version from the raw log banner. Fill in any blank CPU information by hand.

## Compare and return

Compare `runs/independent-repeat/results/verified_measurements.csv` with `results/verified_measurements.csv`. Fill in the differences **new minus reference**, keeping full values in the CSV:

| Mesh | Both residual checks met? | Shock-angle difference (degrees), pressure detector | Pressure-ratio difference | Density-ratio difference | Mach difference |
|---|---|---|---|---|---|
| Coarse | | | | | |
| Medium | | | | | |
| Fine | | | | | |

Return this record and the entire new run folder, including configs, meshes, logs, flow files, manifest and analysis. Remove private absolute paths from a public copy of the manifest/logs first; keep the originals privately. Small differences can depend on the machine and build. Report every difference; do not alter settings or data to force a match. The original same-computer repeat differed by less than 1e-7 in the reported quantities, but that is a comparison point, not a guaranteed tolerance for other systems.

The pressure-based shock detector uses a theoretical pressure threshold. Label its agreement **numerically supported**. A second computer tests reproducibility; it does not by itself settle detector uncertainty or validate real-air physics.
