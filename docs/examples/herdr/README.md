# Herdr reference example

Fictional teaching material for [PAL](../../pal-v0.1.md#reference-environment-herdr).
It shows how a Pal can be presented in [Herdr](https://herdr.dev) and how a session
started there receives the Pal's definition. It is not an installer and grants nothing.

## Presentation

```text
Rowan                         ← Herdr group / workspace label (presentation only)
├─ General                    ← tab = thread "General"
├─ Compare evidence           ← tab = thread "Compare evidence", pane runs execution-evidence on host-a
└─ Interview plan             ← tab = thread "Interview plan", pane runs execution-interview on host-b
```

The label "Rowan" does not make a session Rowan. Only an execution binding does:
see `example:execution-unbound` in
[pal-execution-binding-v0.1.json](../pal-execution-binding-v0.1.json), whose tab
carries the label but has no binding and says so when it opens.

## Starting a session for a Pal

[`pal-launch.example.sh`](pal-launch.example.sh) sketches the launcher pattern:

1. Resolve the execution binding for the Pal and thread from the authority.
2. Fetch the exact current definition revision and verify its hash.
3. Write a disposable delivery copy and start the agent CLI with its supported
   option for appending instructions from a file.
4. Export `PAL_ID`, `PAL_REVISION` and `PAL_DEFINITION_SHA256` into the session.
5. Record the receipt with the binding.

The agent's first message is the opening identification, for example:

```text
Rowan › Interview plan · host-b · rev 4 (3f2a9c1)
Related: Compare evidence (host-a) is drafting the evidence brief.
```

Resuming a session goes through the same launcher, so the current revision is
delivered again and a new receipt is recorded.

## Alternative: an app client tab

A tab can instead run a conversation client of an application backend that
already delivers the definition per operation. The native execution then stays
in its own pane, and the tab exchanges messages in the existing thread contexts.

## Not shown

Credentials, real hosts, real identities, permissions and the authority's API
are deliberately omitted. Use the environment's own supported configuration and
current governing instructions.
