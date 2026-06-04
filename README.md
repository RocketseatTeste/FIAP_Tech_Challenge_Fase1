# projeto_fiap_tech_challenge_nps_fase1

![PyPI version](https://img.shields.io/pypi/v/tech_challenge_nps_fase1.svg)

Projeto de análise de satisfação do cliente baseado em NPS

* [GitHub](https://github.com/FIAPCientistasDados/tech_challenge_nps_fase1/) | [PyPI](https://pypi.org/project/tech_challenge_nps_fase1/) | [Documentation](https://FIAPCientistasDados.github.io/tech_challenge_nps_fase1/)
* Created by [Projeto FIAP](https://fiap.com.br) | GitHub [@FIAPCientistasDados](https://github.com/FIAPCientistasDados) | PyPI [@FIAPCientistasDados](https://pypi.org/user/FIAPCientistasDados/)
* MIT License

## Features

* TODO

## Documentation

Documentation is built with [Zensical](https://zensical.org/) and deployed to GitHub Pages.

* **Live site:** https://FIAPCientistasDados.github.io/tech_challenge_nps_fase1/
* **Preview locally:** `just docs-serve` (serves at http://localhost:8000)
* **Build:** `just docs-build`

API documentation is auto-generated from docstrings using [mkdocstrings](https://mkdocstrings.github.io/).

Docs deploy automatically on push to `main` via GitHub Actions. To enable this, go to your repo's Settings > Pages and set the source to **GitHub Actions**.

## Development

To set up for local development:

```bash
# Clone your fork
git clone git@github.com:your_username/tech_challenge_nps_fase1.git
cd tech_challenge_nps_fase1

# Install in editable mode with live updates
uv tool install --editable .
```

This installs the CLI globally but with live updates - any changes you make to the source code are immediately available when you run `tech_challenge_nps_fase1`.

Run tests:

```bash
uv run pytest
```

Run quality checks (format, lint, type check, test):

```bash
just qa
```

## Author

projeto_fiap_tech_challenge_nps_fase1 was created in 2026 by Projeto FIAP.

Built with [Cookiecutter](https://github.com/cookiecutter/cookiecutter) and the [audreyfeldroy/cookiecutter-pypackage](https://github.com/audreyfeldroy/cookiecutter-pypackage) project template.
