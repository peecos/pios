# Passing on a Package v0.1

Status: **draft for owner review; not adopted.** Concept by Valto Loikkanen,
December 2026. This document is independent of any application, provider,
runtime or storage technology. It belongs with the
[Team Package](team-package-v0.1.md) document and uses its terms. It adds no mandatory service or
compatibility level.

**A package can be passed on when everyone who receives it can see where each
part comes from, what may be done with it, and that nothing private travels
with it.**

Passing on means any transfer: to another team's package, to another person,
or to the public. The creator decides each time a package leaves the
organization or personal system it was made in. Where that is an entity, the
decision is the entity's, taken under its own rules for disclosing its
information; the creator's decisions on names and rights stand within it.

## Origin and rights

Every skill and other item carries a short origin and rights statement of its
own. That statement is the master; the manifest repeats it.

| Line | What it says |
|---|---|
| Created by | Who made the item, and when |
| Knowledge from | Whose teaching, material or method it builds on; "own work" if none |
| Rights status | One of the four below |
| What is agreed or known | In ordinary words: who agreed what with whom, and how it is known |
| Inside | Open, or the recorded restriction |
| Passing on outside | Yes, no, or whom to ask first |
| Acknowledgement | The words to use when the item is used or passed on, if any |
| Recorded | Who wrote the statement, when, and who confirmed it |

| Status | Meaning |
|---|---|
| **Own work** | Everything in it was created by the named creator from their own knowledge |
| **Agreed, not written down** | A known understanding between named people, without written terms. The understanding is stated as it is known |
| **Written terms** | Terms exist in writing; the document is named |
| **Not known** | Nobody has established it. Treated as not to be passed on outside until someone does |

The statement is plain fact. It is not a legal document and creates no legal
terms. Legal words such as "licence" or "copyright" appear only where a named
document backs them. A gap is written as "Not known".

The package description carries the package's own statement, covering what
its creator made: the arrangement, the role blueprints, the workflows and the
creator's own skills. It also carries **acknowledgements**: every included
item whose origin or rights differ, with its source, status and passing-on
line.

1. The package's statement never widens the rights of an included item.
2. **A package travels only as far as its most restricted item allows.**
3. An item that may not travel to a receiver is left out and named as left
   out, with what it did, so the receiver knows what to replace.
4. An "ask first" needs a recorded answer for this receiver; otherwise the
   item is left out.
5. When an item's rights change, its own statement changes first and the
   acknowledgements follow.
6. What was sent, to whom and with which decisions is recorded.

## Names, traces and sensitive content

Checking happens **while making** an item, again before any transfer, and
again when the package type changes. Something made for inside use may later
go outside, and a clean-up left for release is easy to forget.

Looked for: possible secrets, access details, people, organizations and
products, places and machines, and personal information in examples. A
checker lists candidates. A reader also looks for what a pattern cannot see,
such as a recognisable story.

The **names register** is the package's list of every identifiable term
found, with the decision for each, who decided and when.

**The creator decides per term:**

| Decision | Meaning |
|---|---|
| Keep | Wanted everywhere, including outside. May be limited to a stated place, such as the origin statement |
| Keep inside only | Fine inside; must not leave |
| Generalize | Replaced with a neutral description |
| Remove | Taken out |
| Not a name | A plain word the check picked up |

- The creator is shown what was found, with a suggestion for each term, and
  answers term by term. A decision given for some terms is not extended to
  others by analogy.
- **Nothing is cleaned silently.** Removing a name that was meant as credit
  is also a mistake. Terms wait for the creator's decision, with one
  exception.
- **A possible secret is removed at once** from the package and its copies,
  and the creator is told what was removed and where. A secret is never
  kept.
- An agent may on its own record only "not a name". Every other decision is
  the creator's.
- An item that keeps inside-only terms **carries a notice at its top** naming
  them, so that whoever opens or transfers it sees it and asks the creator
  first.
- An undecided term blocks transfer.

## Package type

A package states its type, because packages are prepared differently for
different receivers.

| Type | Meant for | Adds |
|---|---|---|
| **Internal** | Teams inside the same organization or personal system | Nothing extra |
| **Shared** | Named colleagues or partners | A note for the receiver; nothing private |
| **Product** | Buyers or the public | A receiver-facing side (guide, terms, release, versioning) kept apart from the creator's own notes |

The parts are the same in every type. When the type changes, every earlier
"keep inside only" decision is asked again. A package kept beside a product
states its own type, and what receivers actually get is checked so that
nothing internal travels with it.

## Manifest

The manifest lets a receiver check what they got. It states:

- the package name, version and type;
- every file, with an integrity hash;
- **host needs**: what the package expects to find where it is adopted, such
  as a Pal procedure or a way to check workflow definitions;
- the roles, with blueprint identifiers and versions;
- each item's origin and rights, repeated from the item;
- the status of each workflow;
- items left out, undecided terms and other open problems.

**The manifest is built, not written by hand**, so that every package has the
same fields and gaps are reported rather than overlooked.

## Reuse by reference

- **One home.** A skill or role used by several packages has one home. Other
  packages hold a pointer with its version and hash, not an editable copy. A
  hash that no longer matches shows that the shared item has changed.
- **Shared roles have one blueprint.** Each package states only what that
  role answers for there and its primary skills there. A pointer is not a
  second blueprint.
- **A pointer to a shared skill that does not exist yet** says so, and says
  what to use meanwhile.
- **Reuse test.** Before reusing, ask: is it the same work with the same
  inputs? If not, keep a separate skill. The decision and its reason are
  written down either way.
- **One master when condensing.** When skills are shortened from longer
  existing material, one of the two is named as master and the other is
  retired or regenerated.
- The field names used in a pointer are each package's own convention. This
  document adds no fields to PAL.

## Conformance questions

1. Does every item carry its own origin and rights statement, with one of the
   four statuses?
2. Are legal words used only where a named document backs them?
3. Does the package description acknowledge every item whose origin or rights
   differ, without widening any?
4. Does the package travel no further than its most restricted item, with
   items left out named?
5. Was every identifiable term decided by the creator, with only "not a name"
   recorded by an agent?
6. Was every possible secret removed at once and the creator told?
7. Do items with inside-only terms carry a notice at their top?
8. Does the package state its type, and were inside-only decisions asked
   again when the type changed?
9. Was the manifest built, and do shared items appear as pointers with
   version and hash?

## Not specified here

File formats, the form of the names register and the manifest, checker and
builder implementations, hash methods, pointer field names, and commercial or
legal terms for product packages. These are choices for each creator.
