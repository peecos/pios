# Assign an agent runtime role

## Identity
- **Name:** Assign an agent runtime role
- **Definition:** Bind an agent runtime to a defined functional position for a bounded scope and duration without changing the agent's persistent identity.
- **Status:** draft
- **Version:** 0.2

## Core meaning
- **Capability purpose:** Make coordination responsibility, peer or delegated execution relationships, and temporary execution posture explicit and attributable.
- **Meaningful outcome:** An agent has an active, expired, revoked, completed, or rejected runtime-role assignment with scope, authority, responsibilities, relationships, and time bounds.
- **Boundaries — includes:** agent and runtime identity, role definition, scope, duration, responsibilities, reporting or peer relationships, activation, reassignment, completion, revocation, and provenance.
- **Boundaries — excludes:** changing the agent's persistent identity, authoring the agent definition, granting undeclared permissions, executing assigned work, and treating recovery mode or peer relationship as a permanent identity.
- **Terms and concepts:** A runtime `role` may map to `schema.org/Role`: it qualifies how an agent participates in a bounded operational context and remains distinct from the agent itself.

## Interaction Contract MLEs
### Assign or end a runtime role
- **Actor:** The owner or an authorized coordinating agent.
- **Command / intent:** Assign, revise, complete, revoke, or reassign an agent's functional runtime role.
- **Current state:** Agent identity, runtime identity, role definition, current assignments, required authority, task scope, and time bounds can be determined.
- **Policies / invariants:** Role assignment cannot expand permissions beyond explicit grants; identity survives role changes; peer relationship and recovery mode are contextual rather than hidden hierarchy changes; overlapping roles and conflicts are explicit; temporary roles have terminal handling.
- **Transition:** Validate the role and authority, bind it to the agent/runtime and scope, record relationships and time bounds, and activate or reject the assignment.
- **Result:** A current or terminal runtime-role assignment with provenance.
- **Events / effects:** May inform orchestration, routing, visibility, handoff, and responsibility tracking without executing the assigned work.
- **Unknowns:** Universal role taxonomy, conflict precedence, delegation depth, and automatic expiry rules are not established.

## Rules and defaults
### Rules / invariants
- Runtime role and persistent agent identity must remain distinguishable.
- A role assignment must not grant permissions not already authorized through the applicable governance path.
- A coordinator acts within an attributable owner mandate. Technical delegation does not establish a standing reporting hierarchy among persistent peers, and a primary assistant is not a mandatory interaction gateway.
- An enabled persistent position has one accountable operational assignment, which may cover one runtime or an explicitly coordinated team. Record the accountable party, membership, scope and work/writer responsibility; its multiple work assignments retain their own identities.
- Concurrent execution and handoff must preserve operation identity, pending work, unknown outcomes and scoped ownership. Rebinding a role does not authorize duplicate replay or takeover of another writer's work.
### Recommended defaults
- Use the narrowest role, scope, and duration sufficient for the work and record who assigned it and why.

## Unknown / unresolved
- Cross-system role naming, delegation-chain interoperability and enforcement of concurrent assignments remain implementation choices; the [draft reference profile](../../persistent-agent-profile-v0.1.md) does not establish a deployed coordinator or lock service.

## Statement provenance
| Statement | Semantic class | Evidence status | Source / note |
|---|---|---|---|
| Director, manager, worker, peer, and recovery concepts describe runtime responsibility or mode rather than persistent agent identity. | rule/invariant | sourced | [J05–J06](../evidence/statement-provenance.md). |
| Flat owner-facing peers and coordinated execution preserve accountable assignment, scoped mandates and operation continuity. | rule/invariant | sourced | [J15–J16](../evidence/statement-provenance.md); [responsibilities and runtime composition](../../../index.html#agent-responsibilities-and-runtime-composition). |
