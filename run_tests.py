import sys

import pytest

exit_code = pytest.main(
    [
        "-v",
        "--junitxml=test_results.xml",
        "--cov=.",
        "--cov-report=xml",
        "--cov-report=html",
    ]
)

sys.exit(exit_code)
