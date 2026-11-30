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

## API v2 patch loader

The patch catalogue uses loader 1.0.0 (API v2 with the native executable launch bridge), Netfix 0.1.1 and
Gfxfix 1.0.0 from the published
[`v1.0.0` release](https://github.com/it-was-working-yesterday/europa1400-patches/releases/tag/v1.0.0)
of `it-was-working-yesterday/europa1400-patches`. Download URLs are pinned to this release and include
SHA-256 checksums from its `SHA256SUMS.txt`.

Executable mods require the upgraded manager's **Play** button; ordinary game shortcuts bypass them.
The loader itself does not change gameplay. The SDK memory-edit example is source material, not an
installable gameplay mod. Real-game and MSVC validation of the upgraded loader remain outstanding;
install into a copy of the game for testing.

## Contributing

1. Edit the YAML in `data/` (ids are lowercase, unique within a table).
2. Preview the website: `uv sync --group docs` and `uv run mkdocs serve`.
3. Open a pull request with a [Conventional Commits](https://www.conventionalcommits.org/) title (`feat: add ...`).

The website is built and published by GitHub Actions on every push to `master`.
