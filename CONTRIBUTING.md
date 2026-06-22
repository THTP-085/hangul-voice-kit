# Contributing

Thanks for considering a contribution.

## Development

```bash
python -m pip install -e '.[dev]'
ruff check .
ruff format .
pytest
```

Keep changes focused and add tests for behavior changes. Public helpers should remain dependency-light unless there is a strong reason to add a package.

## Tests

Tests use small text fixtures only. Avoid adding large media files to the repository.
