# Maintain an agent definition

## Identity
- **Name:** Maintain an agent definition
- **Definition:** Create and revise the canonical, owner-governed definition of a persistent software agent independently from any runtime instance.
- **Status:** draft
- **Version:** 0.2

## Core meaning
- **Capability purpose:** Make each persistent agent's intended role and operating boundaries inspectable, portable, versioned, and owner-controlled.
- **Meaningful outcome:** A current agent definition exists with stable identity, purpose, responsibilities, skills, limits, permissions, memory scope, source access, operating instructions, model preferences, lifecycle state, and version history.
- **Boundaries — includes:** definition creation, revision, owner approval, identity reference, purpose, responsibilities, skills, limits, permissions, memory and source scopes, operating instructions, model preferences, status, versioning, rollback, and deployment-target references.
- **Boundaries — excludes:** running the agent, synchronizing runtime copies, assigning a temporary runtime role, storing owner memory, executing work, and choosing outward identity for a specific action.
- **Terms and concepts:** An `agent definition` describes a software agent as a governed system actor. Its stable identity is separate from its optional name/persona, reusable professional roles, accountable operational assignment and actual runtime sessions. Where useful, it may map to `schema.org/SoftwareApplication`; runtime roles may map separately to `schema.org/Role`.

## Interaction Contract MLEs
### Maintain definition lifecycle
- **Actor:** The owner or an explicitly delegated agent-governance authority.
- **Command / intent:** Create, revise, activate, suspend, restore, or retire a persistent agent definition.
- **Current state:** The current definition, version history, affected scopes, runtime targets, and change authority can be determined.
- **Policies / invariants:** Canonical definition and runtime copies remain distinguishable; permissions and memory scope are explicit; material changes are versioned and attributable; runtime-local prompts or service memory do not silently become canonical; rollback remains possible.
- **Transition:** Validate the requested changes, create a new definition version or lifecycle state, preserve prior versions and rationale, and record affected runtime targets.
- **Result:** A current, suspended, retired, restored, or rejected versioned agent definition.
- **Events / effects:** May make runtime synchronization, capability discovery, permission review, or deployment actions eligible without performing them.
- **Unknowns:** A [draft reference profile and schema](../../persistent-agent-profile-v0.1.md) supplies one representation; universal wire compatibility, signing and delegation enforcement are not established.

## Rules and defaults
### Rules / invariants
- Agent identity, definition, runtime, memory, activity, and outward representation must not be collapsed into one record.
- A definition change must not be represented as active in a runtime until synchronization is verified.
- Stable identity survives a rename, project change or runtime/provider/host change. Recognized definition, owner adoption, enabled operation and observed execution remain separate states.
- Professional roles may be shared or combined. An optional name, persona, voice interface or coordinator title does not confer authority, expertise or a standing hierarchy among owner-facing peers.
- Historical associations must preserve original execution provenance and remain source-linked and reversible; association with a new identity does not establish past authorship.
### Recommended defaults
- Keep purpose, responsibilities, skills, limits, permissions, memory scope, source access, operating instructions, current state, and evolution history owner-readable.
- Describe life-domain relevance, horizontal or vertical responsibility, visibility, typical skills/tools and optional outcome measures independently. Reference governed History and source coverage instead of accumulating a separate agent biography.

## Unknown / unresolved
- The reference profile is provisional; cross-provider identity resolution, migration, signing and runtime conformance remain implementation work. A structurally valid profile is not proof of adoption or effective access.

## Statement provenance
| Statement | Semantic class | Evidence status | Source / note |
|---|---|---|---|
| Persistent agents require canonical, human-visible and agent-readable definitions distinct from runtime, memory, and activity. | rule/invariant | sourced | [J01–J03](../evidence/statement-provenance.md). |
| Stable identity, independent state axes, optional persona and reversible historical association preserve the definition/execution boundary. | rule/invariant | sourced | [J14–J17](../evidence/statement-provenance.md); [reference profile](../../persistent-agent-profile-v0.1.md). |
