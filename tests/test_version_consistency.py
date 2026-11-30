"""Release guard: all distributions must be bumped together.

The Release workflow publishes four distributions. A partial bump leaves
stale artifacts that either get skipped forever or rejected by PyPI as a
duplicate upload. These checks make that mistake fail in CI, not at tag time.
"""
import re
import unittest
from pathlib import Path

import forge

ROOT = Path(__file__).resolve().parents[1]

PYPROJECTS = {
    "forge-foundation": ROOT / "pyproject.toml",
    "forge-planner": ROOT / "packages/forge-planner/pyproject.toml",
    "forge-mcp-base": ROOT / "packages/forge-mcp/pyproject.toml",
    "forge-proof": ROOT / "packages/forge-proof/pyproject.toml",
}

MODULES = {
    "forge": ROOT / "forge/__init__.py",
    "forge_proof": ROOT / "packages/forge-proof/forge_proof/__init__.py",
}

PINNED = {
    "forge-planner": ROOT / "packages/forge-planner/pyproject.toml",
    "forge-mcp-base": ROOT / "packages/forge-mcp/pyproject.toml",
}


def _grep(path, pattern):
    match = re.search(pattern, path.read_text(encoding="utf-8"), re.MULTILINE)
    if match is None:
        raise AssertionError(f"{pattern!r} not found in {path.relative_to(ROOT)}")
    return match.group(1)


class TestVersionConsistency(unittest.TestCase):
    def test_all_distributions_share_one_version(self):
        versions = {
            name: _grep(path, r'^version\s*=\s*"([^"]+)"')
            for name, path in PYPROJECTS.items()
        }
        self.assertEqual(len(set(versions.values())), 1,
                         f"distributions must be bumped together: {versions}")

    def test_module_versions_match_packaging(self):
        expected = _grep(PYPROJECTS["forge-foundation"], r'^version\s*=\s*"([^"]+)"')
        self.assertEqual(forge.__version__, expected,
                         "forge.__version__ lags the package version")
        for name, path in MODULES.items():
            with self.subTest(module=name):
                self.assertEqual(_grep(path, r'^__version__\s*=\s*"([^"]+)"'), expected)

    def test_dependency_pins_match_release(self):
        expected = _grep(PYPROJECTS["forge-foundation"], r'^version\s*=\s*"([^"]+)"')
        for name, path in PINNED.items():
            with self.subTest(package=name):
                pin = _grep(path, r'forge-foundation>=([^"\s]+)')
                self.assertEqual(pin, expected,
                                 f"{name} pins a different forge-foundation version")


if __name__ == "__main__":
    unittest.main()
