# Contributing

**English** · [Português (Brasil)](docs/community/CONTRIBUTING.pt-BR.md) · [Español](docs/community/CONTRIBUTING.es.md) · [Italiano](docs/community/CONTRIBUTING.it.md) · [עברית](docs/community/CONTRIBUTING.he.md)

Thank you for looking. This is a research repository whose published numbers are sealed, so a few rules differ from an ordinary project.

## Setup

```bash
python3 -I run_all.py   # Python 3.11 or 3.12, standard library only
pip install pytest
pip install ruff   # only for the lint step of the gate
```

## The gate

Every change must leave all of these green (they are what the CI runs):

```bash
python3 -I make_provenance.py --verify && \
python3 -I run_all.py && \
pytest -q && \
ruff check .
```

## Rules

1. **Every published number is asserted by a test.** If a number changes, change the test and say why in the pull request. New functionality (a script, a check, a table) comes with a test in `tests/`, added in the same pull request; the CI runs the suite on every pull request.
2. **Never edit a frozen file.** Frozen: `PREREGISTRATION.md`, `dados/`, `resultados/`, `artigo/artigo-v1.md`, `site/material/`, `codigo/`, `tests/`, `run_all.py`, `output/`. A correction goes in a dated erratum or a new version, never in place.
3. **Check the seal before and after your change** with `python3 -I make_provenance.py --verify`. Files under the seal: 52, recorded in `output/provenance.json`. Under the seal: `resultados/`, `artigo/artigo-v1.md`, `codigo/`, `tests/`, `run_all.py`. Frozen by this rule only, so a change there would not make the check fail: `PREREGISTRATION.md` (files sealed: 0 of 1), `dados/` (files sealed: 22 of 38), `site/material/` (files sealed: 2 of 5), `output/` (files sealed: 0 of 2); `.github/` and the community files are outside it; if a sealed file must change, say so in the pull request, because it needs a new seal and a new version.
4. **No private data.** No personal paths, tokens or private e-mail addresses; the author's public metadata is the only exception.
5. **Decisions go in an ADR** (`docs/adr/`), numbered and dated, never rewritten.

## Welcome

A command from the documentation that fails; an integrity check that fails on an unmodified copy; a published number that does not match its output; a dependency problem; a scientific or editorial disagreement, as a public issue.

## Pull requests

Describe what changed and why in a few lines. Keep commits small; commit messages are in English, imperative, with a title of at most 50 characters. Changes reach `main` only through a pull request that passes the CI checks.

By contributing you agree that your contribution is licensed under GPL-3.0-or-later for code and CC-BY-4.0 for text and data, as stated in `NOTICE`.

## Security

Report vulnerabilities privately; see `SECURITY.md`.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
