"""Extract the supplied NTL v20 ZIP into categorized data/raw subfolders."""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path

DESTINATIONS = {
    "ntl_open_pool.parquet": "core",
    "prompts.parquet": "core",
    "gemini37_unverified.parquet": "quality",
    "removed_rows.csv": "quality",
    "removal_summary.csv": "quality",
    "per_model.csv": "metadata",
    "sources.csv": "metadata",
    "source_protocol.csv": "metadata",
    "fidelity_by_label.csv": "fidelity",
    "fidelity_by_reasoning.csv": "fidelity",
    "fidelity_by_source.csv": "fidelity",
    "typography_match.csv": "versioning",
    "v20_append_log.csv": "versioning",
    "v20_append_by_source.csv": "versioning",
}


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Organize the NTL Open Pool v20 archive under data/raw/."
    )
    parser.add_argument("--zip", required=True, help="Path to the original ZIP archive")
    parser.add_argument("--output", default="data/raw", help="Output directory")
    args = parser.parse_args()

    archive = Path(args.zip).expanduser()
    output = Path(args.output)

    if not archive.is_file():
        raise FileNotFoundError(f"ZIP archive not found: {archive}")

    output.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(archive, "r") as zf:
        available = {
            Path(info.filename).name: info
            for info in zf.infolist()
            if not info.is_dir()
        }

        missing = sorted(set(DESTINATIONS) - set(available))
        if missing:
            raise ValueError(
                "Archive is missing expected files: " + ", ".join(missing)
            )

        for filename, category in DESTINATIONS.items():
            destination = output / category / filename
            destination.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(available[filename], "r") as source:
                destination.write_bytes(source.read())
            print(f"Extracted: {destination}")

    print(f"\nDone. Organized {len(DESTINATIONS)} files in: {output.resolve()}")


if __name__ == "__main__":
    main()
