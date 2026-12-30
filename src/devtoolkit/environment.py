"""Read-only information about the current Python runtime and platform."""

import platform
import sys


def get_environment_info() -> dict[str, str]:
    """Return useful Python and operating-system details.

    Values are descriptive only; environment variables and secrets are never
    inspected or returned.
    """
    return {
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "system": platform.system(),
        "machine": platform.machine(),
        "executable": sys.executable,
    }
