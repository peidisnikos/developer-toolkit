# Developer Toolkit

A small, dependency-light Python library and command-line application for common developer tasks.

**Status:** Alpha (0.1.0). The public API may change before a stable 1.0 release.

## Features

- Validate and consistently format JSON.
- Convert text into URL-friendly slugs.
- Truncate text to a predictable maximum length.
- Calculate SHA-256 checksums for files using chunked reads.
- Run the utilities from Python or the `devtoolkit` command-line interface.

The package has no runtime dependencies and supports Python 3.10 or newer.

## Installation

Install from a local checkout:

```bash
git clone https://github.com/peidisnikos/developer-toolkit.git
cd developer-toolkit
python -m venv .venv
```

Activate the virtual environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\\Scripts\\Activate.ps1
```

Install the package:

```bash
python -m pip install -e .
```

For development, install the test and lint tools too:

```bash
python -m pip install -e ".[dev]"
```

## Python usage

```python
from devtoolkit.files import sha256_file
from devtoolkit.json_tools import pretty_json, validate_json
from devtoolkit.text import slugify, truncate

print(slugify("Hello, Developer World!"))
# hello-developer-world

print(validate_json('{"active": true}'))
# True

print(pretty_json('{"name":"Ada","active":true}'))

print(truncate("A long description", 10))
# A long...
 
print(sha256_file("README.md"))
# hexadecimal SHA-256 digest
```

## Command-line usage

After installation:

```bash
devtoolkit --help
devtoolkit slugify "Hello, Developer World!"
devtoolkit json-format '{"name":"Ada","active":true}'
devtoolkit json-validate '{"name":"Ada"}'
devtoolkit sha256 README.md
```

The JSON validation command exits with status `0` for valid JSON and `1` for invalid JSON. File and input errors are reported on standard error.

## Development

Run the test suite:

```bash
python -m pytest
```

Run the linter:

```bash
ruff check .
```

GitHub Actions runs tests and lint checks for Python 3.10–3.13 on pushes and pull requests.

## Project structure

```text
src/devtoolkit/   Library and CLI source code
tests/            Automated tests
examples/         Small usage examples
.github/workflows CI configuration
```

## Design principles

- Prefer the Python standard library for runtime functionality.
- Keep utilities small, predictable, and documented.
- Test normal cases and important edge cases.
- Avoid claiming performance, security, or adoption metrics that have not been measured.

## Roadmap

- Add a configuration-file inspection utility.
- Add a safe directory summary tool.
- Expand CLI integration tests and API examples.
- Publish tagged releases with release notes.
- Use community feedback to prioritize new utilities.

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before contributing.

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE).
