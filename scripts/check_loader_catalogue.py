"""Check the pinned loader and module downloads used by the manager catalogue."""

from __future__ import annotations

import hashlib
import runpy
import sys
import tempfile
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import yaml


def download(entry: dict, directory: Path) -> Path:
    path = directory / f"{entry['id']}.zip"
    with urlopen(entry["url"], timeout=60) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != entry["sha256"]:
        raise ValueError(f"{entry['id']}: download does not match the catalogue checksum")
    path.write_bytes(data)
    return path


def main() -> None:
    check_packaged_modules = runpy.run_path(sys.argv[1])["check_packaged_modules"]
    catalogue = Path(__file__).resolve().parents[1] / "data/e1400patch.yml"
    entries = yaml.safe_load(catalogue.read_text(encoding="utf-8"))["elements"]
    loader = next(entry for entry in entries if entry["id"] == "e1400patch")
    with tempfile.TemporaryDirectory() as temporary:
        directory = Path(temporary)
        loader_archive = download(loader, directory)
        modules = []
        for entry in entries:
            if entry["type"] != "e1400patch_module":
                continue
            archive = download(entry, directory)
            with ZipFile(archive) as module_zip:
                manifests = [
                    name
                    for name in (f"{kind}/{entry['id']}/patch.ini" for kind in ("patches", "mods"))
                    if name in module_zip.namelist()
                ]
            if len(manifests) != 1:
                raise ValueError(f"{entry['id']}: expected exactly one matching module manifest")
            modules.append((archive, manifests[0]))
        check_packaged_modules(loader_archive, modules)
        print(f"Verified the published loader with {len(modules)} catalogue modules.")


if __name__ == "__main__":
    main()
