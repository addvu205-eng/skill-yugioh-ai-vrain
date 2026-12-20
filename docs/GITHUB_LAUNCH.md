# GitHub launch

## About

An open engineering skill framework with 18 agent skills, 53 presets and a dependency-free Python installer inspired by Yu-Gi-Oh! VRAINS.

## Topics

ai-agents, agent-skills, codex, claude-code, cursor, gemini, software-engineering, yugioh, python

## v1.0.0 release notes

The first release includes 18 focused engineering skills, a 71-entry registry, a standard-library CLI and a deterministic routing validation suite. Install individual skills or complete decks into supported agent directories. The repository includes GitHub Actions checks and contribution templates.

## Publish

Create an empty GitHub repository named skill-yugioh-ai-vrain first. Replace OWNER with your GitHub account or organization. Update the README badge with the same owner before committing.

```sh
git init
git add .
git commit -m "Release skill-yugioh-ai-vrain v1.0.0"
git branch -M main
git remote add origin https://github.com/OWNER/skill-yugioh-ai-vrain.git
git push -u origin main
git tag v1.0.0
git push origin v1.0.0
```
