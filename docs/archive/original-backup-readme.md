# RITA full backup

Private backup of the entire `RIta project` folder, created before local disk cleanup on October 31, 2026.

## Complete backup

Download **all** assets from the `full-backup-2026-10-31` release into one folder. The numbered archive parts contain the whole original folder, including the Python environment, source code, logs, portable builds, existing ZIP packages, and bundled document/index data. Nothing inside the project folder was deliberately excluded.

Files outside that project folder are not included. Source configuration may reference external local folders or an independently installed Ollama model.

- `RITA-complete.zip.part001`, etc.: ordered segments of one ZIP archive.
- `PARTS-SHA256.txt`: checksums of archive parts.
- `FILES-SHA256.txt`: checksums of every original file.
- `RESTORE-RITA.ps1`: verifies parts, joins them, and extracts the complete project.
- `verification.json`: original file count and sizes.

Run the restoration script in PowerShell after downloading all assets:

```powershell
& .\RESTORE-RITA.ps1 -Destination 'D:\RestoredRITA'
```

Choose a destination that does not already exist. Allow space for both the reassembled ZIP and the extracted folder. The original folder is named `RIta project` inside the archive.

## Browse source

`source/` contains the top-level source code and portable packaging scripts for convenient browsing. The release archive is the authoritative full backup.


## External RITA documents and indexes

The complete Documents/index_storage folder (2,116 files) is preserved in the [index-storage supplemental backup](https://github.com/ogunmefun/rita-full-backup-2026-10-31/releases/tag/rita-index-storage-2026-11-01). Download RITA-index-storage.zip and extract it; it contains the original index_storage folder, including documents, summaries, logs, and indexes. SHA-256 file and asset verification accompany the backup. This supplement was added November 1, 2026 before removing the local source folder.
