# Contributing to `vesuvius-worklog`

Thank you for helping keep the Vesuvius Challenge public work log, owned asset catalog, and upstream benchmark archive accurate and reproducible.

## Running Unit Tests

The core catalog and rolling 3-month changelog builder ([`scripts/build_worklog.py`](scripts/build_worklog.py)) uses only the Python 3.12+ standard library:

```bash
python3 -m unittest discover -s tests -v
```

## Coverage Requirements (>= 95%)

Pull requests are checked with `pytest-cov` across all three modules in [`scripts/`](scripts/build_worklog.py) (`build_worklog.py`, `build_charts.py`, and `bench_real_scrolls.py`) using [`.coveragerc`](.coveragerc) with an enforced `--cov-fail-under=95` gate.

Install the full verification and benchmark dependencies in a virtual environment (plus `fonts-dejavu-core` on Debian/Ubuntu) and run:

```bash
pip install Pillow pytest pytest-cov numpy scipy opencv-python-headless zarr vc-delta3d
python -m pytest --cov=scripts --cov-config=.coveragerc --cov-report=term-missing --cov-fail-under=95 tests
```

If total coverage changes materially, regenerate [`assets/coverage.svg`](assets/coverage.svg) so it stays within 1.0 percentage point of the measured coverage report.

## Docker Verification

Build and run the self-contained test container locally before opening a pull request:

```bash
docker build -t vesuvius-worklog:ci .
docker run --rm vesuvius-worklog:ci
```

## `worklog.toml` & `README.md` Sync Rules

- Edit [`worklog.toml`](worklog.toml) (`tracked_repos`, `exclude_repos`, `keywords`, `repo_aliases`, `[[assets]]`, `[projects.*]`, and `[[manual_entries]]`) rather than hand-editing the auto-generated blocks in [`README.md`](README.md).
- Preserve the four HTML sync comment markers (`CATALOG:START`, `CATALOG:END`, `WORKLOG:START`, and `WORKLOG:END`) in `README.md`; each marker must appear **exactly once** and in order.
- Validate deterministic chart rendering after touching [`scripts/build_charts.py`](scripts/build_charts.py) or `data/*.csv`:

```bash
python3 scripts/build_charts.py
```

## Synthetic-Only Test & Data Hygiene

- **Offline deterministic tests only:** All tests under `tests/` must run offline using synthetic fixtures, temporary directories, and `unittest.mock` stubs—never make live HTTP, GitHub API, Hugging Face API, or S3 requests in unit tests, and do not add `# pragma: no cover` exclusions to bypass testing.
- **No private or restricted data:** Never commit credentials, private experiment ledgers, unpublished papyrus readings, sealed scroll coordinates, raw scroll CT voxel arrays, or model weights. Scroll CT crops referenced by summary CSVs derive from [Vesuvius Challenge Open Data](https://scrollprize.org/data) (**CC BY-NC 4.0**), while repository code and scripts remain **MIT** licensed ([`LICENSE`](LICENSE)).
