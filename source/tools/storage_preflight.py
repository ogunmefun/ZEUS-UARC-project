"""Read-only storage inspection. No install, extraction, deletion or model startup."""
import argparse
import json
import shutil
import zipfile
from pathlib import Path


def inspect(workspace, archive=None):
    path = Path(workspace).expanduser().resolve()
    if not path.is_dir():
        raise ValueError("Workspace must be an existing directory.")
    usage = shutil.disk_usage(path)
    result = {"workspace": str(path), "free_bytes": usage.free}
    if archive is not None:
        archive = Path(archive).expanduser().resolve()
        with zipfile.ZipFile(archive) as z:
            files = [item for item in z.infolist() if not item.is_dir()]
            unpacked = sum(item.file_size for item in files)
            result["zip"] = {
                "name": archive.name,
                "compressed_bytes": archive.stat().st_size,
                "uncompressed_bytes": unpacked,
                "file_count": len(files),
                "space_for_extraction_only": usage.free >= unpacked,
            }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", help="Existing target directory")
    parser.add_argument("--zip", help="Optional existing complete ZIP (not a split part)")
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.workspace, args.zip), indent=2))
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        parser.exit(1, f"Preflight failed: {error}\n")


if __name__ == "__main__":
    main()
