# Workflow Definition v0.1

Status: **draft for owner review; not adopted.** Concept by Valto Loikkanen,
December 2026. This format is independent of any application, provider,
runtime, storage or drawing technology. It is used inside a
[team package](team-package-v0.1.md) and aligns with [PAL](pal-v0.1.md) and
the [Unified Communication History](unified-communication-history-v0.1.md),
whose text governs wherever a rule from there is mentioned here. It adds no
mandatory service or compatibility level.

**A workflow definition is a plain-text description of a process. Its two
tables, steps and connections, are the master. Everything else is generated
from them or linked to them.**

Writing, checking or drawing a workflow does not execute, approve or publish
anything.

## The definition

A definition has a short header and two tables. The header gives the name,
the status, a one-sentence purpose, the inputs that must exist before the
first step, the outcome after the last step, and the roles used. The
definition is readable as it stands, without any viewer.

## Steps

| Field | Meaning |
|---|---|
| ID | Short and stable. Never reused for a different step. |
| Step | What is done, as a short verb phrase. |
| Type | `work`, `review`, `owner-decision`, `publish` or `verify`. |
| Responsible | One role that answers for the step. |
| Skill | The skill or skills used, or none. |
| Deliverable | What the step leaves behind that someone else can inspect. |
| History | `message` or `internal`; see "Steps and the history". |

The first row is where the process starts.

| Type | Meaning |
|---|---|
| `work` | Something is produced or changed. |
| `review` | A deliverable is examined and a recommendation given. A recommendation is not a decision. |
| `owner-decision` | A human who holds the decision decides. |
| `publish` | Something leaves the team for its audience. |
| `verify` | The published result is observed and compared with what was approved. |

Rules:

1. **Roles, not Pals.** A definition names roles. Who holds each role, a
   human or a Pal, is a dated assignment in the team's instance, so the same
   definition serves another team unchanged.
2. **Every owner decision is its own step**, with the role `Owner` as
   responsible. `Owner` is a role name in this format. It stands for the
   human who holds the decision for the team: the history owner in person;
   or, for an entity, a human holding the matching decision right under the
   entity's rules; or the assigned manager within what they may decide.
3. **Prepared, published and verified are separate steps.** Prepared is not
   published. Published is not verified.

## Connections

| Field | Meaning |
|---|---|
| From, To | Step IDs. |
| Kind | One of the three below. |
| Condition | As the kind requires. |

| Kind | Meaning | Condition |
|---|---|---|
| `next` | The To step follows. | Not needed. |
| `conditional` | Followed only when the condition holds. | Required. |
| `return` | Work goes back to an earlier step. | Required: what sends it back. |

Whether work passes to another role is shown by the Responsible column of the
two steps; it needs no connection kind of its own. Position in a table or a
drawing means nothing. Only a connection states order.

## Status

| Status | Use when |
|---|---|
| `designed` | The process is intended; no run has been recorded. |
| `reported` | Dated records describe it being followed; the definition says which. |
| `measured` | Real runs have been recorded against this version of the definition. |

Set the status from the records that exist. When in doubt, use the lower one.

## Steps and the history

What enters the history is defined in the history document
([What enters the history](unified-communication-history-v0.1.md#what-enters-the-history)).
A definition applies it by marking each step:

| Mark | The step produces | Where it is recorded |
|---|---|---|
| `message` | Communication with a human: a decision, a checkpoint or status report, a notice that something was published. | In the history owner's history, as a message that refers to the artifacts and working records it rests on. |
| `internal` | Work whose result is a working record: a draft, a review report, a verification record. The step itself requires no communication to a human. If people write to each other while doing it, those messages are in the history like any others. | As a working record, referred to by the messages that rely on it. |

- **An `owner-decision` step is always marked `message`.** The request for
  the decision and the dated decision are both messages in the history.
  The role responsible for the step that leads into the decision writes the
  request. Where several steps lead in, or the decision is the first step,
  the definition names the requesting role in the step's Deliverable.
  Where the history owner keeps decision records (an entity normally does),
  the decision message links to the record.
- **A `publish` step** delivers to an audience outside the team. The history
  holds the notice of that delivery, with a reference to what was published.
- The mark says where a deliverable is recorded. Who may see it follows the
  team's disclosure lines and the history document's boundaries.

## Checks a definition must pass

A checker, or a careful reader, refuses a definition when:

1. a step type, connection kind, status or history mark is not one of those
   listed;
2. a step ID is reused, or a connection names a step that does not exist;
3. a step other than the first has no connection leading to it;
4. a `conditional` or `return` connection has no condition;
5. an `owner-decision` step has a responsible role other than `Owner`;
6. an `owner-decision` step is marked `internal`.

## Guidance a package may turn into checks

These are recommended. A package may make any of them a hard check for its
own workflows.

- **A review step is done by a different role than the step it reviews.**
  Revising one's own work is better written as a work step. Whether the two
  roles have different holders is a matter for when roles are assigned, not
  for the definition.
- **A publish step is followed by a verify step.**
- **`Owner` is responsible only for `owner-decision` steps.** If `Owner`
  appears on another type of step, ask whether a decision is hidden in it.
- **A definition holds no instance content**: no names of Pals or people, no
  facts about the particular subject, no account names, credentials, private
  locations or run history.
- **A reader test.** Someone who did not write the definition reads only the
  tables and says who decides what and what blocks publication. If they
  cannot, fix the tables, not the drawing.

## Drawings

A drawing is a generated diagram of the two tables. It is not edited by hand,
and it states whether it shows a designed, reported or measured process.
**A drawing never counts as approval, execution or publication.**

## Runs

A run is recorded in the instance, not in the definition. A run record names
the version of the definition it followed, gives dated evidence for each step
and says what is unknown. Nothing is invented so that a run looks complete: no
events, no timestamps. Run records are working records; the messages sent
during a run are in the history and link to them.

## Illustrative example

An invented process, shown only as an example of the format.

Name: guide-update. Status: designed. Purpose: publish a revised visitor
guide, with a human deciding before anything is published. Inputs: the
current guide and a list of changes with their sources. Outcome: a published
and verified guide and a report on the outcome. Roles used: Editor, Research,
Owner.

| ID | Step | Type | Responsible | Skill | Deliverable | History |
|---|---|---|---|---|---|---|
| S1 | Draft the revised guide | work | Editor | guide-writing | Draft guide | internal |
| S2 | Check the draft against the sources | review | Research | accuracy-review | Review report | internal |
| S3 | Decide: publish or ask for changes | owner-decision | Owner | - | Decision request and dated decision | message |
| S4 | Publish the guide | publish | Editor | - | Published address and notice | message |
| S5 | Verify the published guide against the approved draft | verify | Research | publication-verify | Observation record | internal |
| S6 | Report the outcome | work | Editor | - | Checkpoint report | message |

| From | To | Kind | Condition |
|---|---|---|---|
| S1 | S2 | next | - |
| S2 | S1 | return | a statement is not supported by its source |
| S2 | S3 | conditional | review passed |
| S3 | S1 | return | changes were asked for |
| S3 | S4 | conditional | approved |
| S4 | S5 | next | - |
| S5 | S4 | return | the published guide differs from the approved draft |
| S5 | S6 | conditional | everything observed |

The history receives the decision request and the decision (S3), the
publication notice (S4) and the report (S6). The draft, the review report and
the observation record remain working records that those messages refer to.

## Conformance questions

1. Are the two tables the master, readable without any viewer?
2. Does every step have one responsible role, and are roles used in place of
   Pals and people?
3. Is every owner decision its own step, and are preparing, publishing and
   verifying separate steps?
4. Does every conditional and return connection state its condition?
5. Is the status true to the records that exist?
6. Is every step marked `message` or `internal`, and is every owner decision
   a message that links to a decision record where one is kept?
7. Does the package say which of the guidance items it treats as hard checks?
8. Are drawings generated, and is no drawing treated as approval, execution
   or publication?
9. Are runs recorded in the instance with dated evidence and stated unknowns?

## Not specified here

The text format of the tables, the checker and drawing technology, viewers,
how a run is executed or scheduled, the form of run and decision records, and
how standing permissions to publish are granted. These are choices for each
package and each history owner.
