## What changes, and why

<!-- Two or three lines. Link the issue if there is one. -->

## Checks

- [ ] `python3 -I make_provenance.py --verify`
- [ ] `python3 -I run_all.py`
- [ ] `pytest -q`
- [ ] `ruff check .`
- [ ] I did not edit a frozen file (`PREREGISTRATION.md`, `dados/`, `resultados/`, `artigo/artigo-v1.md`, `site/material/`, `codigo/`, `tests/`, `run_all.py`, `output/`), or this is a new version
- [ ] A number, a claim or a behaviour changed: the test that locks it changed too
- [ ] New functionality has a test in `tests/`, added in this pull request
- [ ] No secret, token, personal path or e-mail address in the diff

By contributing you agree that your contribution is licensed under the terms in `NOTICE`.
