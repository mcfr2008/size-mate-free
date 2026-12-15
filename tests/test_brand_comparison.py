"""Run with Playwright for Node and SIZEMATE_TEST_URL pointing to a seeded dev server."""
import os
import subprocess
from pathlib import Path

import pytest


@pytest.mark.skipif(not os.getenv("SIZEMATE_TEST_URL"), reason="Requires a running Django server")
def test_mobile_brand_comparison():
    script = Path(__file__).with_name("brand_comparison.cjs")
    subprocess.run(["node", str(script), os.environ["SIZEMATE_TEST_URL"]], check=True, timeout=60)
