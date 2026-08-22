<div align="center">

<pre>
<span style="color:#58a6ff">╔═════════════════════════════════════════════════════════════════════════════════╗</span>
<span style="color:#58a6ff">║</span> <span style="color:#3fb950">██████╗ ██╗██████╗ </span><span style="color:#6e7681">   </span><span style="color:#79c0ff">██╗</span><span style="color:#6e7681">   </span><span style="color:#f0883e"> ██████╗ ██████╗ ███╗   ███╗███╗   ███╗██╗████████╗</span> <span style="color:#58a6ff">║</span>
<span style="color:#58a6ff">║</span> <span style="color:#3fb950">██╔══██╗██║██╔══██╗</span><span style="color:#6e7681">   </span><span style="color:#79c0ff">██║</span><span style="color:#6e7681">   </span><span style="color:#f0883e">██╔════╝██╔═══██╗████╗ ████║████╗ ████║██║╚══██╔══╝</span> <span style="color:#58a6ff">║</span>
<span style="color:#58a6ff">║</span> <span style="color:#3fb950">██║  ██║██║██║  ██║</span><span style="color:#6e7681">   </span><span style="color:#79c0ff">██║</span><span style="color:#6e7681">   </span><span style="color:#f0883e">██║     ██║   ██║██╔████╔██║██╔████╔██║██║   ██║   </span> <span style="color:#58a6ff">║</span>
<span style="color:#58a6ff">║</span> <span style="color:#3fb950">██║  ██║██║██║  ██║</span><span style="color:#6e7681"> ─ </span><span style="color:#79c0ff">██║</span><span style="color:#6e7681"> ─ </span><span style="color:#f0883e">██║     ██║   ██║██║╚██╔╝██║██║╚██╔╝██║██║   ██║   </span> <span style="color:#58a6ff">║</span>
<span style="color:#58a6ff">║</span> <span style="color:#3fb950">██████╔╝██║██████╔╝</span><span style="color:#6e7681">   </span><span style="color:#79c0ff">██║</span><span style="color:#6e7681">   </span><span style="color:#f0883e">╚██████╗╚██████╔╝██║ ╚═╝ ██║██║ ╚═╝ ██║██║   ██║   </span> <span style="color:#58a6ff">║</span>
<span style="color:#58a6ff">║</span> <span style="color:#3fb950">╚═════╝ ╚═╝╚═════╝ </span><span style="color:#6e7681">   </span><span style="color:#79c0ff">╚═╝</span><span style="color:#6e7681">   </span><span style="color:#f0883e"> ╚═════╝ ╚═════╝ ╚═╝     ╚═╝╚═╝     ╚═╝╚═╝   ╚═╝   </span> <span style="color:#58a6ff">║</span>
<span style="color:#58a6ff">╚═════════════════════════════════════════════════════════════════════════════════╝</span>
</pre>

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
