# Developer Toolkit

A dependency-light Python library and command-line application for practical development tasks.

**Version:** 0.2.0 · **Status:** Alpha · **Python:** 3.10+

Developer Toolkit favors small, documented, read-only utilities built on the Python standard library. It has no runtime dependencies.

## Features

- **JSON:** validate, format and compare JSON documents.
- **Text:** create URL-friendly slugs and truncate strings.
- **Checksums:** calculate SHA-256 file hashes using chunked reads.
- **Environment:** inspect Python and operating-system details without reading environment variables or secrets.
- **Directory reports:** count files, total bytes and extensions recursively.
- **Duplicate detection:** find identical files by content hash without modifying files.
- **Timestamps:** convert Unix timestamps to timezone-aware UTC datetimes.
- **CLI:** access common utilities from the devtoolkit command.

## Installation

```bash
git clone https://github.com/peidisnikos/developer-toolkit.git
cd developer-toolkit
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\\Scripts\\Activate.ps1
```

Install the package and optional development tools:

```bash
python -m pip install -e ".[dev]"
```

## Python examples

```python
from devtoolkit.directory import analyze_directory, find_duplicate_files
from devtoolkit.environment import get_environment_info
from devtoolkit.files import sha256_file
from devtoolkit.json_tools import json_equal, pretty_json, validate_json
from devtoolkit.text import slugify, truncate
from devtoolkit.timestamps import unix_to_datetime

print(slugify("Hello, Developer World!"))
print(truncate("A long description", 10))
print(validate_json('{"active": true}'))
print(pretty_json('{"name":"Ada","active":true}'))
print(json_equal('{"a":1}', '{ "a": 1 }'))
print(sha256_file("README.md"))
print(get_environment_info())
print(analyze_directory("."))
print(find_duplicate_files("."))
print(unix_to_datetime(0))
```

## Command-line usage

```bash
devtoolkit --help
devtoolkit slugify "Hello, Developer World!"
devtoolkit json-format '{"name":"Ada","active":true}'
devtoolkit json-validate '{"name":"Ada"}'
devtoolkit json-equal '{"a":1}' '{ "a": 1 }'
devtoolkit sha256 README.md
devtoolkit env
devtoolkit file-report .
devtoolkit duplicates .
devtoolkit timestamp 0
```

Exit codes: commands return 0 on success; JSON validation and comparison return 1 when the result is false; input and filesystem errors return 2.

## Development

```bash
python -m pytest
ruff check .
```

GitHub Actions runs tests and lint checks on Python 3.10–3.13 for pushes and pull requests.

## Project structure

```text
src/devtoolkit/       Library and CLI source code
tests/                Automated tests
examples/             Usage examples
.github/workflows/    Continuous integration
```

## Safety and scope

- Utilities that inspect directories do not delete, move or modify files.
- Duplicate detection compares file content; it does not remove duplicates.
- Environment inspection reports runtime/platform metadata only and does not expose environment variables.
- SHA-256 is provided for integrity checks, not password storage or authentication.

## Roadmap

- Add configuration-file inspection with clear format support.
- Add more cross-platform CLI tests.
- Publish tagged releases and package artifacts after API feedback.
- Prioritize additions based on actual user needs.

## Contributing

Issues and pull requests are welcome. Read CONTRIBUTING.md before contributing.

## License

MIT. See LICENSE.
