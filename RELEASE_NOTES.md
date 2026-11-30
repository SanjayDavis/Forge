# RELEASE_NOTES.md

This file is generated per release: copy the matching `## [x.y.z]`
section from CHANGELOG.md here (strip the heading level), commit it with
the version bump, and tag. The Release workflow reads this file as the
GitHub Release body.

## How to cut a release

1. Update CHANGELOG.md (`[Unreleased]` -> `[x.y.z] - date`).
2. Copy that section into RELEASE_NOTES.md, replacing the content below
   the marker.
3. Bump versions in the four pyproject.toml files + forge/__init__.py +
   packages/forge-proof/forge_proof/__init__.py.
4. Run the full suite + compliance suite locally.
5. Commit ("release: bump to x.y.z — ..."), tag `vx.y.z`, push both.
6. The Release workflow builds, tests, publishes a GitHub Release from
   RELEASE_NOTES.md, and uploads to PyPI via Trusted Publishing.
   PyPI publishing requires a one-time "pypi" environment on GitHub
   with the trusted-publisher binding for all four projects.

<!---release-notes--->
0.1.0b2 - docs/packaging respin of the first beta.

The kernel and public SDK are unchanged (SPEC v1, no API changes). This
release fixes defects a client would hit when following the shipped docs:

- The SDK executor snippet in README and docs/API.md was missing
  `forge.start()`, so `verify()` failed on a `todo` task. It now shows the
  working six-call flow.
- PyPI metadata now declares Beta; compliance-test counts match the suite.
- Added SECURITY.md for private vulnerability reports.
- forge-proof now includes its MIT LICENSE in the distribution.
- The release workflow now stages only versions that are not yet on PyPI,
  so all four distributions can be published together safely.

Note: automated PyPI publishing still requires the four Trusted Publishing
bindings (see docs/B1_READINESS.md). Until they exist on PyPI, tags produce
a GitHub Release but the pypi job fails with invalid-publisher.
