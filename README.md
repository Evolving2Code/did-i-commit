<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner.svg" type="image/svg+xml">
  <source srcset="assets/banner.svg" type="image/svg+xml">
  <img src="assets/banner.png" alt="did-i-commit" width="800" />
</picture>

### The CLI that tells you what you already know, but meaner.

[![Bash](https://img.shields.io/badge/bash-100%25-1f425f?logo=gnu-bash)](https://www.gnu.org/software/bash/)
[![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)](#)
[![Maintenance](https://img.shields.io/badge/maintained-never%20again-red)](#)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Friday](https://img.shields.io/badge/friday%20detection-enabled-orange)](#)

</div>

---

Every dev tool wants to add AI, dashboards, and a Slack integration.

**This one just checks if you've committed. And judges you accordingly.**

## Install

```bash
curl -o did-i-commit https://raw.githubusercontent.com/Evolving2Code/did-i-commit/main/did-i-commit
chmod +x did-i-commit
sudo mv did-i-commit /usr/local/bin/
```

## Usage

```bash
$ did-i-commit
```

That's it. That's the whole interface.

## In action

Three moods. One command.

<br>

<p align="center">
  <strong>✅ Clean repo</strong> · <code>exit 0</code>
</p>
<p align="center">
  <picture>
    <source srcset="assets/demo-clean.svg" type="image/svg+xml">
    <img src="assets/demo-clean.png" alt="did-i-commit on a clean repo" width="100%" />
  </picture>
</p>

<br>

<p align="center">
  <strong>⚠️ 12 hours dirty</strong> · <code>exit 1</code>
</p>
<p align="center">
  <picture>
    <source srcset="assets/demo-day.svg" type="image/svg+xml">
    <img src="assets/demo-day.png" alt="did-i-commit after 12 hours of dirty changes" width="100%" />
  </picture>
</p>

<br>

<p align="center">
  <strong>🔴 Friday override</strong> · <code>exit 1</code> · overrides every tier
</p>
<p align="center">
  <picture>
    <source srcset="assets/demo-friday.svg" type="image/svg+xml">
    <img src="assets/demo-friday.png" alt="did-i-commit on Friday" width="100%" />
  </picture>
</p>

<details>
<summary><strong>📟 See what it says at every stage of your decline</strong></summary>
<br>

| Time since last commit | did-i-commit says |
|---|---|
| ✅ Clean | `Fully committed. Suspiciously responsible of you.` |
| 0–1 hour | `You have uncommitted changes. Totally normal.` |
| 1–6 hours | `Still uncommitted. It's fine. Everything is fine.` |
| 6–24 hours | `It's been a day. Your laptop could die right now.` |
| 1–3 days | `Three days. This is now a personality trait.` |
| 3–7 days | `A WEEK. Are you even going to remember what this code does?` |
| 7+ days | `This is no longer "in progress." This is a hostage situation.` |
| Any tier, if Friday | `It's Friday. Sir. Commit.` |

</details>

## Why

Because `git status` gives you facts. This gives you consequences.

## License

MIT — do whatever you want, just don't blame this repo for your feelings.
