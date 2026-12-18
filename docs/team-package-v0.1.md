# Team Package v0.1

Status: **draft for owner review; not adopted.** Concept by Valto Loikkanen,
December 2026. This format is independent of any application, provider, runtime
or storage technology. It builds on [PAL](pal-v0.1.md) and on the
[Unified Communication History](unified-communication-history-v0.1.md), whose
text governs wherever a rule from there is mentioned here. It adds no
mandatory Core API, service or compatibility level.

**A team is a live group. A team package is the reusable description a team
can be started from. Copying a package never copies a team.**

A team package is what makes PAL's **Staff in a Box** concrete.

## Team, team package and instance

| Term | Meaning |
|---|---|
| **Team** | People and Pals organized around a purpose, with dated membership. It lives in one history owner's scope and has its own identifier. |
| **Team package** | The reusable, copyable description: roles, skills, workflows and templates. It names no individual and activates nothing. |
| **Instance** | Everything added to make a package into one team, and what that team then accumulates: the team record, manager, memberships, Pals with identities, assignments, the filled subject brief, outlets and accounts, who may publish, registers and run records. It is kept outside the package. |
| **History owner** | The person or entity whose history the team's communication belongs to, as defined in the history document. |
| **Creator** | Whoever made the package. The creator decides about passing it on; where the package was made inside an entity, that decision is the entity's, under its own rules. |
| **Manager** | The human assigned to one team at adoption, who decides how that team is set up and run. |

A package never contains anything that belongs to an instance, nor
credentials, grants or private locations.

## Ground rules

1. **Pals are who, skills are how, workflows are in what order.** A standing
   responsibility becomes a role, a repeatable way of working a skill, an
   order of steps with decisions a workflow.
2. **Technical agents and sessions do the work under a Pal's name.** They are
   not team members. More throughput means more of them, not more Pals.
3. **Roles, not names.** A package names roles. Who holds a role is decided at
   adoption and recorded in the instance.
4. **Few roles, many skills.** Add a role only when a new standing
   responsibility appears. Otherwise add a skill.
5. **Pals are peers.** No Pal manages another unless a mandate says so.
6. **One accountable role per objective.** Each workflow names it.
7. **Pals propose; humans decide.** Every decision a human must take appears
   as its own step in a workflow.
8. **Skills are open** to every team and Pal inside one organization or
   personal system unless separately decided. A role's primary skills are a
   starting point, not a limit. Open inside is not the same as free to pass on
   outside.
9. **One master for each thing.** A Pal's definition lives where its own
   authority keeps it. A package refers to it and does not copy it.

A **mandate** is the record of what a Pal or person may do in a given
context, as in PAL's
[Descriptive guidance and deterministic constraints](pal-v0.1.md#descriptive-guidance-and-deterministic-constraints).

## What a package contains

| Part | Contents |
|---|---|
| **Package description** | Purpose and for whom; the roles and what each answers for; which decisions are reserved for a human; the checkpoints; default audience and disclosure lines. In PAL's terms it is a staff blueprint: it grants no mandate and no access. |
| **Role blueprints** | One per role, with optional name suggestions kept apart. |
| **Skills** | How each kind of work is done. They contain no facts about any particular subject. |
| **Workflows** | Each process as a [workflow definition](workflow-definition-v0.1.md). |
| **Templates** | Empty forms, such as the subject brief, registers and report formats. |

The **subject brief** is the form in which a team writes down the facts about
the particular thing it works on, so that skills need not contain them.
**Checkpoints** are the points at which the team stops and reports to the
manager before going on. A package that is passed on also carries a names
register and a manifest; see [Passing a package on](#passing-a-package-on).

## Role blueprints

A role is described by a PAL blueprint: `definition_kind: blueprint`, with
**no `pal_id` and no `pal_name`**. A package's role blueprints should carry a
`blueprint_id` and a `blueprint_version`, so that a later Pal can record which
version it came from. The blueprint states the primary purpose, typical
contributions, working principles and primary skills. It grants no mandate
and no access.

Name suggestions may accompany a role. They are kept apart from the
blueprint.

A role blueprint may include a short optional section, **What this role
follows over time**: for example claims and their sources for a research
role, or commitments and dependencies for a coordinating role. It states the
lens through which the holder's maintained perspective is produced (history
document, [Time zoom and maintained perspectives](unified-communication-history-v0.1.md#time-zoom-and-maintained-perspectives)).
It is descriptive and grants no access.

## Adoption

Adopting a package creates one team for one history owner. Nothing in a
package is active before that. The **Pal procedure** is the history owner's
own way of creating a Pal and binding it to the sessions that represent it
(PAL, [Executions: binding, identification and own work](pal-v0.1.md#executions-binding-identification-and-own-work)).
This document does not repeat it.

1. **State the history owner scope** the team lives in: a person's or an
   entity's.
2. **Create the team as a live record**: its own identifier, purpose, status
   and the package version it was adopted from.
3. **Assign the human manager**, by name and with the date.
4. **Record memberships.** Every member, human or Pal, has a dated membership
   with a start and, later, an end. A team may have several humans.
5. **Fill each needed role** (below). A role may stay unfilled.
6. **Name each new Pal** with the overlap check (below).
7. **Record each assignment** (below).
8. **Bind each Pal** by the Pal procedure. Until a Pal is bound, a session
   working for the team says that it is a technical session and does not
   present itself as the Pal.
9. **Set the audience and disclosure lines**, fill in the templates, and
   record the first real run of a workflow.

### Filling a role

A human may hold any role. For a role held by a Pal, PAL distinguishes three
actions, and the manager chooses per role:

- **Engage an existing Pal**, giving it a further assignment. One Pal,
  several teams.
- **Create a new Pal** from the role's blueprint, recording
  `origin_blueprint_ref` to the exact version.
- **Engage an independent Pal** that is operated by another party, through an
  explicit relationship and mandate.

When a Pal with a parallel function already exists, merging or keeping two is
the manager's decision. The package gives no default.

| Favours one merged Pal | Favours two separate Pals |
|---|---|
| The same person works with both and wants one relationship | Different people or audiences are served, or one must not see the other's context |
| The work needs one consistent voice or judgement across teams | An independent second view is the point |
| The load is light enough for one standing responsibility | The responsibilities would compete for priority, or differ in language, domain or pace |
| Fewer names to keep apart | Different history owners, hosting, grants or lifetimes; one team may later be handed over |

The decision and its reason are recorded. History is never copied silently
from one Pal to another.

### Name overlap check

Before a name is accepted it is checked against known Pals, people, teams and
products. A name fails if it equals, sounds like or shortens a known one. A
checker can do the mechanical part; the manager judges the rest. **The list
of known names is supplied by the manager.** An agent does not search private
records to build one. The result is recorded with the name.

### Assignments

An assignment is a dated relation between a role and its holder, a human or a
Pal. It records the team, the role, the holder, the start, the end when it
ends, the version of the role blueprint in force, and who decided. For a Pal
it also refers to the mandate it works under. A change of holder ends one
assignment and starts another, so earlier holders stay on record.

- One holder may have roles in several teams, and several roles in one team.
- A reviewer and the writer of the same piece should not be the same holder.
  This is worth checking when roles are assigned, because a workflow sees
  only roles. It is guidance, not a hard check.
- A Pal that holds several roles follows over time the combination of what
  those roles follow.

## Manager and coordinator

The assigned human manager decides how the team is set up and run: who holds
each role, what is published, and how the team changes. For a person's team
the manager is normally the history owner in person. In an entity, the
manager acts within the decision rights the entity's own rules give them.
Matters those rules reserve are decided by whoever holds that right, and the
manager brings them there.

A **coordinator** is an optional role for routing work and hand-offs. A Pal
may hold it. It decides nothing on behalf of other roles and has no authority
over other Pals unless a mandate gives it.

Both are named side by side in the team record.

## The team in the history

A team has no history of its own. Its human-facing communication is part of
its history owner's one history, under the rules of the history document:
[What enters the history](unified-communication-history-v0.1.md#what-enters-the-history),
[Boundaries](unified-communication-history-v0.1.md#boundaries) and
[Person and entity](unified-communication-history-v0.1.md#person-and-entity).
Those rules are not restated here. What is specific to a team:

- **Default audience.** The package description says who the team's output is
  for by default: the manager, named recipients or the public.
- **Default disclosure lines.** The package description says, per role, what
  that role may tell, to whom and in what form, from what it can access. The
  adopted team may narrow these defaults. It widens them only by the
  manager's recorded decision.
- **Status goes to the manager as a message.** Registers and run records are
  working records that the message links to. They are not a second history.
- **Channel view.** A team or a project may be given a channel in the
  history. Team, project and channel keep distinct identities.
- **A Pal engaged from another scope**, such as a person's own Pal working in
  an entity's team, is a member here under this team's mandate.
- **Not a team.** A group of technical agents started for one job is not a
  team.

## Passing a package on

[Passing on a Package](passing-on-a-package-v0.1.md) gives the rules for a
package that goes to another team, person or the public: origin and rights
of each item, the names check, package type, the manifest, and referring to
shared skills and roles without copying them.

## Changing a package

A changed package gets a new version. The previous one is superseded, not
deleted. Teams
that adopted the package are told what changed; a new version is an available
update, not permission to overwrite a team. A team may differ from the
package it came from, and its instance records the difference.

## Relation to other documents

- **[Unified Communication History](unified-communication-history-v0.1.md)**
  is the foundation: the history owner, what enters the history, boundaries.
- **[PAL](pal-v0.1.md)** defines Pals, blueprints and mandates. PAL uses
  "assignment" for a Pal's scoped mandate; here it means the dated holding
  of a role, and for a Pal it refers to that mandate.
- **[Workflow Definition](workflow-definition-v0.1.md)** defines how a
  package's processes are written down.
- **[Passing on a Package](passing-on-a-package-v0.1.md)** covers what a
  package needs before it travels.
- **[Entourage in a Box](entourage-in-a-box-v0.1.md)** describes Staff in a
  Box combined with PIOS for a person. The combination for an entity is
  Business in a Box.

## Conformance questions

1. Are the team and the team package kept apart, with nothing from an
   instance inside the package?
2. Is every role described by a blueprint without `pal_id` and `pal_name`,
   with name suggestions kept apart?
3. Does the adopted team have its own identifier, history owner scope,
   purpose, status and dated memberships including humans?
4. Is every assignment dated, with the blueprint version in force, so that
   earlier holders stay on record?
5. Is the human manager named, and does any coordinator act without
   authority over other Pals unless a mandate gives it?
6. Does the package description give default audience and disclosure lines,
   and has the team set its own?
7. Does status reach the manager as a message in the one history, with
   registers and run records linked?

## Not specified here

File formats, folder layouts, the Pal procedure, the concrete form of
mandates, grants and boundary rules, and how team, membership and assignment
records are stored. These are choices for each creator and each history
owner.
