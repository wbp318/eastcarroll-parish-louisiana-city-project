# Obsidian vault sync

Every `git push` of `main` mirrors this repo's Markdown into the private Obsidian vault (`~/Documents/second_brain`) and pushes the vault, so the second-brain note stays current.

- **Hook:** `.githooks/pre-push` calls `tools/obsidian_sync.py`. It never blocks the push.
- **Engine:** the vault's own `.brain/sync_repo.py` copies every tracked `.md` file to `_repos/eastcarroll-parish-louisiana-city-project/` and refreshes the file list in `Projects/Ventures/eastcarroll-parish-louisiana-city-project.md`. Only those two paths are committed in the vault.
- **Enable on a fresh clone:** `git config core.hooksPath .githooks`
- **By hand:** `python tools/obsidian_sync.py` (add `--no-push` or `--dry-run`).
- **Turn off once:** `OBSIDIAN_SYNC=0 git push`. Never push the vault: `OBSIDIAN_SYNC_PUSH=0`.
- **Vault elsewhere:** set `OBSIDIAN_VAULT`.
- Keep personal notes in the vault note under "My notes", not in `_repos/` (copies there are overwritten).
