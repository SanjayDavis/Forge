# Security Policy

## Supported Versions

| Version | Supported |
| ------- | --------- |
| `0.1.0b2` | Yes |
| < `0.1.0b2` | No |

Forge is in beta. Security fixes are made against the current release only.

## Reporting a Vulnerability

Please do **not** open a public GitHub issue for a security bug.

Report privately by either:

- Emailing the maintainer at **psanjuknl@gmail.com**, or
- Using GitHub's private vulnerability reporting on this repository
  (the **Security** tab → **Report a vulnerability**).

Include as much of the following as you can:

- A description of the vulnerability and its potential impact.
- The affected version (e.g. `0.1.0b2`) and platform.
- Steps to reproduce, including a minimal proof of concept if possible.
- Any known workaround or suggested fix.

You should receive an acknowledgement on a best-effort basis, typically
within a few days. We will keep you informed as we investigate and
confirm a fix; if the report is declined, we will explain why.

## Scope

Forge is a zero-dependency, stdlib-only Python project. Reports about
the kernel, CLI, plugins shipped in this repository, and the published
`forge-foundation` package are in scope. Issues in third-party services
or downstream consumers should be reported to their maintainers.
