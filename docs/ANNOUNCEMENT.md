# Launch copy — Forge 0.1.0b2

Ready-to-publish drafts. Keep the claims honest: this is a beta of a
**state layer for agent systems**, not a finished agent product.

## Core pitch (one sentence)

> Forge is a zero-dependency, event-sourced task graph for AI coding
> agents: the planner proposes, the kernel decides, and every change
> is replayable.

## Show HN — title

Show HN: Forge – replayable task state for AI coding agents

## Show HN — body

I've been building Forge, a deterministic project kernel for AI coding
agents. The idea: conversations and markdown plans are a bad place to
keep project state — they're lossy, unreplayable, unauditable. So every
change (from an LLM, an agent, or a human) has to be proposed, validated,
and committed through a kernel into an append-only event log.

The planner proposes; the kernel decides. Clients only see a ~500-token
context contract for the next task, never the whole graph. Verify is a
kernel gate, not a self-reported LLM status.

- Five completed proof projects with committed event logs, including a
  114-task, four-agent swarm and a CHIP-8 emulator built by driving the
  kernel. You can re-derive the artifacts with `forge proof check`.
- Stdlib-only, zero runtime dependencies, Python 3.10+, MIT.
- SDK is one class (`ForgeClient`); planner, MCP server, and proof tools
  are separate installable packages over the same protocol.

It's beta (`0.1.0b2`), and the honest caveat is in the README: if you're
an individual developer who wants an agent to write your project, Forge
is not that tool yet — it's the foundation those tools would sit on.
The public SDK is not frozen until rc1, and the external-validation gate
(5 independent users, 3 completed projects) is still open.

Code: https://github.com/SanjayDavis/Forge
Install: `pip install forge-foundation forge-planner`
Release notes: https://github.com/SanjayDavis/Forge/releases/tag/v0.1.0b2

Happy to answer questions about the design or the proofs.

## r/Python — title

Forge 0.1.0b2: a zero-dependency, event-sourced task graph for AI coding agents

## r/Python — body

Forge is a stdlib-only Python library that gives coding agents a
deterministic place to keep project state. Instead of letting an agent
edit a plan directly, clients submit structured proposals; the kernel
validates and atomically commits them to an `events.log`, and the graph
is rebuilt by folding that log.

What that buys you: replay, audit, deterministic scheduling (ready/next/
blockers), verifier gates, and a small context package per task.

Five proof projects ship with their raw event logs and derived artifacts:
flask-todo, CHIP-8, a C++ parser, a Rust CLI, and a 4-agent / 114-task
swarm. The compliance suite maps one-to-one to invariants I1–I7 and
passes against any conforming implementation.

- `pip install forge-foundation forge-planner`
- `forge -d demo init && cd demo && forge plan "Build a Snake game" --commit`
- Docs: https://github.com/SanjayDavis/Forge/tree/master/docs

MIT, Python 3.10+, zero runtime dependencies. Beta: the API isn't frozen
yet, and the README explicitly says this isn't an "agent that writes your
app" — it's the state layer underneath one. Feedback and external users
are very welcome.

## LinkedIn / dev.to — post

Most AI coding agents keep their state in a conversation. That state is
hard to replay, hard to audit, and changes every time the prompt changes.

Forge takes a different approach: project state is an append-only event
log, and every change — from an LLM, an agent, or a human — must go
through a kernel as a proposal. The kernel validates it, commits it, and
rebuilds a deterministic task graph. Agents get a focused context
contract for the next task; "done" is decided by a verifier gate, not by
the agent.

We just released 0.1.0b2. The repo includes five completed proof projects
with their real event logs — from a CHIP-8 emulator to a 114-task,
four-agent swarm — so the claims can be checked rather than trusted.
It's MIT licensed, stdlib-only, and zero-dependency.

It's a beta foundation for people building agent systems, not a
finished end-user agent. If that's your world, I'd value your feedback:
https://github.com/SanjayDavis/Forge

## GitHub Discussion — body

**Forge 0.1.0b2 is out.**

Forge is a deterministic project kernel for autonomous software
engineering: an event-sourced task graph where clients propose changes
and the kernel validates and commits them. The goal is replayable,
auditable project state underneath whatever agent you use.

- Release: https://github.com/SanjayDavis/Forge/releases/tag/v0.1.0b2
- PyPI: https://pypi.org/project/forge-foundation/0.1.0b2/
- Proof corpus: https://github.com/SanjayDavis/Forge/blob/master/proofs/INDEX.md
- Docs: https://github.com/SanjayDavis/Forge/tree/master/docs

This release is a docs/packaging respin after a client-readiness audit:
fixed SDK example, Beta metadata, SECURITY.md, license packaging, and a
safer release workflow. The kernel and public SDK are unchanged.

**Where I'd especially like feedback:** Does the SDK surface make sense
for an agent client you're building? Are the proof artifacts convincing?
What's missing before rc1's API freeze?

Beta caveat, stated plainly: the external-validation gate (5 independent
users, 3 completed projects) is still open, and the public SDK is not
frozen yet.

## Guardrails — do not claim

- "Stable", "production-ready", "1.0", or a frozen API (rc1 is not earned)
- "An AI agent that writes your project" (the README says the opposite)
- External validation numbers we haven't actually earned
