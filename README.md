# ohtuvarasto
Repo for Ohjelmistotuotanto week 1 exercises 1-13

## Varastosovellus

Install dependencies with `uv sync`, then start the web interface with:

```sh
uv run --directory src flask --app web:create_app run
```

Run the tests with `uv run pytest`.

[![CI](https://github.com/jesundma/ohtuvarasto/actions/workflows/main.yml/badge.svg)](https://github.com/jesundma/ohtuvarasto/actions/workflows/main.yml)

[![codecov](https://codecov.io/gh/jesundma/ohtuvarasto/graph/badge.svg?token=BZPE6PN59I)](https://codecov.io/gh/jesundma/ohtuvarasto)