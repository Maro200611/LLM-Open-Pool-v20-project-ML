# Data directory

Keep original files unchanged in `raw/`, organized by category:

- `raw/core/`: main passages and prompts
- `raw/quality/`: unverified and removed-row audit files
- `raw/metadata/`: model, source, and collection protocol metadata
- `raw/fidelity/`: label/source/reasoning fidelity summaries
- `raw/versioning/`: v20 append logs and typography analysis

Derived, cleaned, or feature-engineered files belong in `processed/`.

Raw data is excluded from Git because the main Parquet file exceeds GitHub's regular file-size limit. Do not commit credentials or data you are not licensed to redistribute.
