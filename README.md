# LLM Open Pool v20 — Data Science Project

End-to-end Data Science project exploring the **Name That LLM Open Pool v20** dataset.

## Project objective

Investigate whether text passages can be used to identify the LLM that generated them, while evaluating label reliability, source effects, data leakage, and generalization.

> Confirm the prediction target and usable columns from the actual Parquet schema before modeling. Do not assume every metadata or fidelity field is a valid model feature.

## Dataset

The supplied archive contains 14 files:

- Core data: `ntl_open_pool.parquet`, `prompts.parquet`
- Quality review: `gemini37_unverified.parquet`, `removed_rows.csv`, `removal_summary.csv`
- Model/source metadata: `per_model.csv`, `sources.csv`, `source_protocol.csv`
- Fidelity analysis: `fidelity_by_label.csv`, `fidelity_by_reasoning.csv`, `fidelity_by_source.csv`
- Additional analysis/versioning: `typography_match.csv`, `v20_append_log.csv`, `v20_append_by_source.csv`

The main Parquet file is about 169 MB, exceeding GitHub's regular 100 MB file limit. Raw data is excluded from Git. Obtain the dataset from its authorized original distribution and keep it locally under `data/raw/`. Do not redistribute source files unless their license and terms permit it.

## Quick start (Windows / PowerShell)

1. Clone this repository.
2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
4. Organize the supplied ZIP:
   ```powershell
   python scripts/prepare_data.py --zip "C:\path\to\archive (1).zip"
   ```
5. In VS Code, select the `.venv` interpreter and open the notebooks.

## Repository layout

```text
data/
  raw/
    core/
    quality/
    metadata/
    fidelity/
    versioning/
  processed/
notebooks/
  person_a/
  person_b/
src/
  data/
  features/
  models/
scripts/
reports/
  figures/
models/
```

## Two-person workflow

- **Person A — Data Understanding & EDA:** schema inspection, data dictionary, validation, exploratory analysis, and feature engineering.
- **Person B — Data Quality & Modeling:** label/source/fidelity analysis, quality checks, baseline and candidate models, and evaluation.
- **Both:** agree on the target, split strategy, leakage controls, final interpretation, and report.

## Reproducibility and leakage controls

- Keep raw data unchanged.
- Save transformations and derived datasets under `data/processed/`.
- Split data before fitting vectorizers or learning preprocessing parameters.
- Use grouped or source-aware splits where appropriate; document the rationale.
- Do not use post-hoc fidelity metrics, target-derived fields, or test-set information as training features.
- Record random seeds, package versions, and experiment settings.

## License and attribution

The dataset's license and redistribution conditions must be followed. This repository's code and documentation do not change the dataset's original license. Add the exact original dataset URL and required attribution here before public redistribution.
