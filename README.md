# 📚 Europa 1400 Database

Which versions of **Europa 1400: The Guild** (*Die Gilde*) exist, and which community patches and fixes fit them.

**Players:** you do not need anything from here. The
[Europa 1400 Manager](https://github.com/europa1400-community/europa1400-manager) reads this database and installs the
right patches for your game. To look things up, browse the website:
**[europa1400-community.github.io/europa1400-database](https://europa1400-community.github.io/europa1400-database/)**

---

## What is in here

YAML tables in [`data/`](data/):

| Table | Content |
|---|---|
| `edition.yml`, `version.yml`, `language.yml`, `distribution.yml`, `drm.yml` | editions, versions, languages, distributions (GOG, Steam, CD), copy protection |
| `executable.yml`, `executable_to_metadata.yml` | game executables and which version they belong to |
| `patch.yml` | third-party patches (DDrawCompat, DXVK, dxwrapper, ...) |
| `e1400patch.yml` | patch loader and patches of [europa1400-patches](https://github.com/europa1400-community/europa1400-patches) (manager 1.2 or newer) |
| `metadata_to_patch.yml` | which patch fits which game version |
| `recommendation.yml` | recommended and optional patches and settings per game version (one-click setup in manager 2.0) |
| `game_file.yml` | SHA-256 of known game files for exact version detection (manager 2.0) |

The manager downloads the tables from the `master` branch, so a merged change reaches every player at the next start.
Older managers fail on patch types they do not know: new patch types go into a table of their own (like
`e1400patch.yml`), not into `patch.yml`.

## Upgrades test channel

This branch uses packages from the published
[`v1.0.0` release](https://github.com/it-was-working-yesterday/europa1400-patches/releases/tag/v1.0.0)
of `it-was-working-yesterday/europa1400-patches`: loader from the experimental `shadowfix-v0.1.2` release (reports 0.0.0, API v2 with the native executable launch bridge),
Fadefix 0.1.0, Netfix 0.1.1 and Gfxfix 1.0.0. Download URLs are pinned to this release and include SHA-256 checksums
from its `SHA256SUMS.txt`. Fadefix is offered for English GOG Gold 2.06, where it was tested.
Messagefilter 0.1.2 is optional for German Gold 2.06 and uses packages pinned to
[`messagefilter-v0.1.2`](https://github.com/it-was-working-yesterday/europa1400-patches/releases/tag/messagefilter-v0.1.2).
The development loader from `shadowfix-v0.1.2` supplies required symbols; 0.1.2 updates only the module. Enable `messagefilter=1` in
`[patches]` of `e1400patch/e1400patch.ini`. In-game validation is pending; multiplayer needs
the patch on every receiving client.
The SDK memory-edit example is source material, not an installable gameplay mod.

To use this catalogue with the upgraded Windows manager, close the manager and launch it from PowerShell:

```powershell
$env:E1400_MANAGER_DATABASE_URL = 'https://raw.githubusercontent.com/it-was-working-yesterday/europa1400-database'
& 'C:\Users\Public\Desktop\europa1400-manager-gui-windows.exe'
```

Use the actual executable filename if different. On the **Manager** page, set **Database branch** to
`feature/Upgrades` and click **Reload**. The source should show online. The branch setting is saved; the URL
environment variable applies to this PowerShell session and must be set again on future launches.
Alternatively clone this repository, check out `feature/Upgrades`, and set `E1400_MANAGER_DATABASE_DIR` to its
absolute `data` folder before launching (this overrides online loading).

Install into a copy of the game for testing. Launch with the upgraded manager's **Play** button: ordinary game
shortcuts bypass executable mods. Real-game and MSVC validation of the upgraded loader remain outstanding.

## Contributing

1. Edit the YAML in `data/` (ids are lowercase, unique within a table).
2. Preview the website: `uv sync --group docs` and `uv run mkdocs serve`.
3. Open a pull request with a [Conventional Commits](https://www.conventionalcommits.org/) title (`feat: add ...`).

The website is built and published by GitHub Actions on every push to `master`.

Shadowfix 0.1.2 is optional for German Gold 2.06, pinned to the `shadowfix-v0.1.2` release with its matching development loader. It refines room shadow grids to reduce large gaps near raised geometry. Enabled when installed: launch with the manager's normal Play button. No environment variable or CMD script is required. Disable with `shadowfix=0` under `[patches]` in `e1400patch/e1400patch.ini`, or uninstall through the manager. A successful in-game test was reported; broader visual and performance verification remains pending.
