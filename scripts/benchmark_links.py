"""Measure link I/O and journal work using throwaway Windows junctions."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import statistics
import tempfile
import time
from unittest.mock import patch

from linkmanager import core
from linkmanager.config import LinkSpec


def trial(count: int, location: Path | None) -> dict[str, float | int]:
    with tempfile.TemporaryDirectory(prefix="link-bench-", dir=location) as directory:
        root = Path(directory)
        sources, links = root / "sources", root / "links"
        sources.mkdir()
        links.mkdir()
        specs = []
        for i in range(count):
            source = sources / str(i)
            source.mkdir()
            for j in range(6):
                folder = source / str(j)
                folder.mkdir()
                for k in range(35):
                    (folder / f"{k}.txt").touch()
            specs.append(LinkSpec("benchmark", str(source), str(links / str(i)), "junction"))
        service = core.LinkService(root / "state")
        with (patch.object(core, "_reject_existing_cycles", wraps=core._reject_existing_cycles) as scans,
              patch.object(service, "_store", wraps=service._store) as stores):
            start = time.perf_counter()
            created = service.execute(service.preview(specs))
            create_ms = (time.perf_counter() - start) * 1000
            if not created["success"]:
                raise RuntimeError(created["message"])
            create_scans, journal_writes = scans.call_count, stores.call_count
        start = time.perf_counter()
        removed = service.unlink(specs)
        remove_ms = (time.perf_counter() - start) * 1000
        if not removed["success"]:
            raise RuntimeError(removed["message"])
        if not all((Path(spec.source) / "0" / "0.txt").is_file() for spec in specs):
            raise RuntimeError("Unlink unexpectedly changed a source")
        return dict(create_ms=create_ms, remove_ms=remove_ms,
                    cycle_checks=create_scans, journal_writes=journal_writes)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, help="Existing directory for the synthetic fixture")
    args = parser.parse_args()
    summary = []
    for count in (1, 12):
        samples = [trial(count, args.root) for _ in range(3)]
        summary.append(dict(junctions=count, **{
            key: round(statistics.median(sample[key] for sample in samples), 1)
            for key in samples[0]
        }))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
