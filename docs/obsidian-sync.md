# Obsidian vault sync

Every git push of main, and every git pull that updates main after a PR merge, mirrors this repo's Markdown into the private Obsidian vault (~/Documents/second_brain) and pushes the vault, so the second-brain note stays current.

```mermaid
flowchart LR
    PUSH[git push main] --> HOOK[.githooks/pre-push]
    PULL[git pull after a PR merge] --> HOOK2[.githooks/post-merge]
    HOOK2 --> TOOL
    HOOK --> TOOL[tools/obsidian_sync.py]
    TOOL --> ENG[vault .brain/sync_repo.py]
    ENG --> COPY[copy tracked .md to vault _repos/]
    ENG --> NOTE[refresh file list in Projects/Ventures note]
    COPY --> VPUSH[commit and push vault]
    NOTE --> VPUSH
    HOOK -. never blocks .-> PUSH
    OFF[OBSIDIAN_SYNC=0] -. skips .-> HOOK
```

- **Hook:** [.githooks/pre-push](../.githooks/pre-push) calls [tools/obsidian_sync.py](../tools/obsidian_sync.py). It never blocks the push.
- **Engine:** the vault's own .brain/sync_repo.py copies every tracked .md file to _repos/eastcarroll-parish-louisiana-city-project/ and refreshes the file list in Projects/Ventures/eastcarroll-parish-louisiana-city-project.md. Only those two paths are committed in the vault.
- **Enable on a fresh clone:** git config core.hooksPath .githooks
- **By hand:** python tools/obsidian_sync.py (add --no-push or --dry-run).
- **Turn off once:** OBSIDIAN_SYNC=0 git push. Never push the vault: OBSIDIAN_SYNC_PUSH=0.
- **Vault elsewhere:** set OBSIDIAN_VAULT.
- Keep personal notes in the vault note under "My notes", not in _repos/ (copies there are overwritten).

## Sequence of a sync

```mermaid
sequenceDiagram
    participant U as You
    participant GH as GitHub
    participant H as post-merge hook
    participant T as tools obsidian_sync.py
    participant E as vault sync_repo.py
    participant V as Vault repo
    U->>GH: Open pull request
    GH-->>GH: CI passes, auto-merge
    U->>H: git pull on main
    H->>T: Run sync
    T->>E: Copy tracked Markdown
    E->>V: Write mirror and refresh note
    T->>V: Commit only the mirror and note
    T->>V: Push vault
```

## States of the vault copy

```mermaid
stateDiagram-v2
    [*] --> Current
    Current --> Stale: PR merged on GitHub
    Stale --> Current: git pull on main runs the hook
    Stale --> Current: python tools/obsidian_sync.py by hand
    Current --> Skipped: OBSIDIAN_SYNC is 0
    Skipped --> Current: unset it and pull again
```

## What gets copied where

```mermaid
flowchart LR
    R1[README.md] --> M[Vault _repos folder mirror]
    R2[docs folder Markdown] --> M
    R3[.github Markdown] --> M
    M --> N[Vault project note file list]
    NOTE[My notes section] -. never overwritten .- N
```
