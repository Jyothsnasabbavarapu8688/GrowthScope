# GrowthScope – Project Validation Report (`PROJECT_VALIDATION_REPORT.md`)

**Validation Date:** 2026-12-26  
**Environment:** Windows 11, Python 3.13.5 (fresh `.venv` from `requirements.txt`), DuckDB 2.0.1, pandas 3.1.2, statsmodels 0.15.0, scikit-learn 1.10.0, Streamlit 1.69.0, Plotly 7.3.0

---

## 1. Pre-Publish Audit Summary (Fresh `.venv`)

| Check | Command / Source | Result |
|---|---|---|
| Dependency Consistency | `.\.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` |
| Runtime Imports vs `requirements.txt` | AST import scan across all `.py` files | `0` missing runtime packages (`pyarrow` used implicitly by Parquet I/O) |
| Streamlit Entry & CLI | `.\.venv\Scripts\streamlit.exe --version` | `Streamlit, version 1.69.0` |
| Raw Data Quality Gate | `.\.venv\Scripts\python.exe -m src.data.quality` | `11 PASS, 0 WARN, 0 FAIL` |
| Deployment Mart Parity | SHA-256 comparison (`data/processed/` vs `data/deploy/`) | `14 / 14` Parquet marts match (`297.5 KB` total, `0` mismatches) |
| Dashboard Rendering & Navigation | `AppTest` across `app.py`, `Home.py`, and `01..08` | `app.py` + `9 / 9` pages rendered cleanly with zero exceptions |
| Interactive Filters | `AppTest` on Pages 02, 03, 06, 07 | All 4 filter checks passed |
| DuckDB SQL Models & Queries | `build_duckdb_connection()` + 11 domain queries | `11 / 11` domain SQL queries executed with non-empty results |
| Python Syntax Compilation | `py_compile.compile()` across all project `.py` files | All files compiled cleanly |
| Stats & ML Marts (`data/deploy/` fallback) | Direct checks + `tests/test_statistics_and_ml.py` | SRM, two-proportion z-test, power, and `data/deploy/` fallback passed |
| Notebooks | JSON validity, GrowthScope branding, portable root path | `5 / 5` valid, portable, and branded (executed cleanly in prior run) |
| Markdown Links & Screenshots | Regex link check + Pillow image inspection | `14 / 14` local links valid (`0` broken); `9 / 9` PNGs at `1440×1050` |
| Branding & Secrets Scan | Full-repo scan across non-cache text files | `0` legacy names, URLs, repo refs, absolute paths, or secrets (outside intentional negative assertions in `tests/test_dashboard.py`) |

---

## 2. Prior Full `pytest` & `ruff` Run (2026-12-25)

Prior to the `.venv` being rebuilt from runtime-only `requirements.txt`:
- **`pytest -v`:** **`49 passed`, `0` failed, `0` skipped** (`145.27s`), covering `test_analysis.py` (5), `test_dashboard.py` (15), `test_generator.py` (5), `test_quality.py` (4), `test_sql_pipeline.py` (17), and `test_statistics_and_ml.py` (3).
- **`ruff check .`:** **`All checks passed!`** (`0` errors).
- **Dashboard re-run after CSS polish:** `pytest tests/test_dashboard.py -v` → **`15 passed`**.

*(Note: After rebuilding `.venv` solely from `requirements.txt`, `pytest` and `ruff` are not installed inside `.venv`. Run `pip install pytest ruff` before executing `pytest -v` and `ruff check .` locally.)*

---

## 3. Changes Applied During Final Review

1. **`.streamlit/config.toml`:** Enabled `enableCORS = true` (removes Streamlit's cross-origin warning while preserving local and cloud functionality).
2. **`tests/test_statistics_and_ml.py`:** Added fallback from `data/processed/` to `data/deploy/` so ML/experiment mart invariant tests execute on a fresh GitHub clone without requiring raw data regeneration.
3. **`README.md`:** Clarified that `data/deploy/` (<300 KB) enables instant dashboard startup on a fresh clone and added `pip install pytest ruff` ahead of `pytest -v` / `ruff check .`.
4. **`reports/PROJECT_VALIDATION_REPORT.md`:** Replaced literal legacy project strings with generic wording and updated validation records to reflect the fresh `.venv`.

---

## 4. Known Notes & Limitations

- All data is synthetically generated (`SEED = 42`) for analytics demonstration and does not represent real company or customer performance.
- GrowthScope has no live deployment URL yet; it is initialized locally on `main` with no remotes or commits and is ready for manual review before GitHub publishing.
- Dev tools (`pytest`, `ruff`) are optional dependencies not included in runtime `requirements.txt`; install them with `pip install pytest ruff` before running the test suite or linter in a fresh environment.
