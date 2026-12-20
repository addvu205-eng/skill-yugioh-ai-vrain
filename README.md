# skill-yugioh-ai-vrain

A compact engineering skill library inspired by Yu-Gi-Oh! VRAINS. Eighteen standalone skills and 53 parameterized presets cover the 71 names in the supplied catalog. Names serve as labels for testable engineering practices.

[![CI](https://github.com/addvu205-eng/skill-yugioh-ai-vrain/actions/workflows/ci.yml/badge.svg)](https://github.com/addvu205-eng/skill-yugioh-ai-vrain/actions/workflows/ci.yml)

## Architecture

```mermaid
flowchart TD
  R[71 registry entries] --> F[18 flagship skills]
  R --> P[53 presets]
  P --> F
  F --> C[CLI installer]
  C --> A[Agent skill directories]
```

## Deck reference

| Deck | Flagships |
| --- | --- |
| playmaker | `storm-access`, `code-talker-alive`, `three-effects` |
| soulburner | `burning-draw`, `salamangreat-reincarnation` |
| varis | `borreload-detonation`, `rokket-reload`, `anti-glare-shield` |
| blue-angel | `trickstar-gig`, `marincess-transcend` |
| the-gore | `dinowrestle-revolution`, `goukis-comeback` |
| ghost-gal | `personal-spoofing`, `altergeist-preparations` |
| spectre | `the-mother-tree-sees-all`, `sunavalon-luxuriance` |
| akira-zaizen | `tindangle-gate`, `isometric-inferno` |

## Install

Requires Python 3.10 or newer. From the repository root, install a deck into the current project with one command.

```sh
python3 bin/yugioh-skills.py install --deck playmaker --target claude
python3 bin/yugioh-skills.py install --skill storm-access --target codex
python3 bin/yugioh-skills.py install --all --target generic --dest ./skills-export
```

Targets use .claude/skills, .cursor/skills, .agents/skills, .gemini/skills or installed-skills respectively. Use --dest to override the directory. Existing differing files are protected from overwrite. Presets install a focused copy of the parent with the preset name and activation context. Agent support and discovery settings can vary by version.

## Explore

```sh
python3 bin/yugioh-skills.py list --tier flagship
python3 bin/yugioh-skills.py inspect burning-awakening
python3 bin/yugioh-skills.py doctor
python3 tests/validate_repo.py
```

## Storm Access example

Before: "Make the build faster."

After: "Measure the clean build baseline. Test three independent bottlenecks in stages. Preserve build outputs and record median time over five runs. Aim for a tenfold improvement only if measurements support it. Stop and report the remaining bottleneck if the target is infeasible."

## Roadmap

Evaluate separate catalogs for the DM, GX and 5D's eras after reviewing overlap and routing evidence. Add presets only with concrete use cases and regression prompts.

## License

MIT for the repository's original code and documentation. Yu-Gi-Oh! names belong to their respective rights holders. This project is unofficial and unaffiliated.
