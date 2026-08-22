# did-i-commit

You forgot to commit. Again.

`did-i-commit` checks your git working tree and tells you how irresponsible you are, with escalating commentary based on how long your changes have been sitting there.

## Install

```bash
curl -fsSL https://raw.githubusercontent.com/Evolving2Code/did-i-commit/main/did_i_commit.py \
  -o ~/.local/bin/did-i-commit && chmod +x ~/.local/bin/did-i-commit
```

Or, if you insist on packaging a one-file joke:

```bash
pip install git+https://github.com/Evolving2Code/did-i-commit.git
```

## Usage

```bash
did-i-commit
```

Clean repo:

```
Fully committed. Suspiciously responsible of you.
```

Dirty repo (a few hours):

```
Still uncommitted. It's fine. Everything is fine.
```

Friday, still dirty:

```
It's Friday. Sir. Commit.
```

Plain output for scripts:

```bash
did-i-commit --quiet
```

Exit code `0` when clean, `1` when dirty.

## License

MIT
