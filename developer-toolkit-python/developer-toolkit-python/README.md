# Developer Toolkit

A practical, beginner-friendly collection of small Python utilities for everyday development tasks.

> **Project status:** Alpha (0.1.0). APIs may change before the first stable release.

## Features

- **JSON tools:** validate and pretty-print JSON.
- **Text tools:** create URL-friendly slugs and safely truncate text.
- **File tools:** calculate SHA-256 checksums without loading an entire file into memory.
- **CLI:** run common tasks from your terminal.
- **No runtime dependencies:** built on the Python standard library.

## Requirements

- Python 3.10 or newer.

## Install for development

```bash
git clone https://github.com/YOUR-USERNAME/developer-toolkit.git
cd developer-toolkit
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install the package and development tools:

```bash
python -m pip install -e ".[dev]"
```

## Quick start

```python
from devtoolkit.json_tools import pretty_json, validate_json
from devtoolkit.text import slugify
from devtoolkit.files import sha256_file

print(slugify("Hello, Developer World!"))  # hello-developer-world
print(validate_json('{"active": true}'))   # True
print(pretty_json('{"active":true}'))
print(sha256_file("README.md"))
```

## Command-line usage

```bash
devtoolkit slugify "Hello, Developer World!"
devtoolkit json-format '{"name":"Ada","active":true}'
devtoolkit json-validate '{"name":"Ada"}'
devtoolkit sha256 README.md
```

For help:

```bash
devtoolkit --help
```

## Run tests and lint

```bash
python -m pytest
ruff check .
```

## Project layout

```text
src/devtoolkit/   Library source code
tests/            Automated tests
.github/workflows CI workflow
examples/         Small usage examples
```

## Roadmap

- [ ] Add a configuration-file inspector.
- [ ] Add a safe directory tree summary tool.
- [ ] Add type hints and API documentation for every public utility.
- [ ] Publish versioned releases with changelog entries.
- [ ] Gather user feedback before expanding the API.

## Contributing

Issues and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before contributing.

## License

MIT. See [LICENSE](LICENSE).

## Project metrics

Please add only verifiable numbers here (for example, GitHub stars, downloads, contributors, or releases). Do not invent adoption or usage statistics.
