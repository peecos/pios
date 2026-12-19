# What's new

What changed in the PIOS reference framework and what was learned from real implementations, in plain words. Updates are changes to the framework; learnings are practices that proved themselves in use.

Human-readable page and RSS: `updates/index.html`, `updates/feed.xml`. Source of this file: `updates/updates.json` (run `python3 tools/build_updates.py`).

**Have your agent follow this.** Give an agent a daily timer and this instruction:

> Once a day, read the RSS feed at https://peecos.github.io/pios/updates/feed.xml and the latest commits of https://github.com/peecos/pios. Summarize anything new since your last check in a few lines, and assess what, if anything, applies to my own setup and what I would have to change to use it. If nothing is new, say so in one line.

## December 2026

- **2026-12-19 · Learning: Working practices from first implementations** New draft companion: a Pal's current active work list, each Pal's own view of the one history by period (day to year, each level written from the one below), learning in tiers with unlearning and alignment, landscape views (considered, prioritized, active), boundaries that follow need, and lessons from changing a running environment. *Applies to: Anyone running Pals or agent teams for real work.* [Document](https://github.com/peecos/pios/blob/main/docs/working-practices-from-first-implementations-v0.1.md)
- **2026-12-19 · Learning: Communication history: two clarifications from first use** A message is recorded with what is actually known: a sender that cannot be determined is stated as such, never filled in. A Pal's message started by a schedule or another program is a notice, marked so that views can include or leave out notices. *Applies to: Anyone implementing a shared history across tools.* [Document](https://github.com/peecos/pios/blob/main/docs/unified-communication-history-v0.1.md)
- **2026-12-19 · Update: Master §17.7: progressive maturity of work** How much planning, validation and assurance a piece of work needs depends on its intended use, its maturity and its real risk. Work is built in small increments that are fit for their declared use; verification is proportionate; shaping, producing, evaluating and accepting are distinct responsibilities; and work stops improving when its agreed outcome is met. *Applies to: Anyone directing agents or teams that tend to over-build or over-check.* [Master, §17.7](https://peecos.github.io/pios/)
- **2026-12-18 · Update: Unified communication history, team packages, workflow definition, Entourage in a Box** One owner, one chronological history of human-facing communication across all tools; topics and threads are tags; tools attach through a few connection points. A team package describes a reusable team (roles as blueprints, skills, workflows) that an owner adopts. The master's History section is aligned with it. *Applies to: Personal and team setups with more than one agent or tool.* [Unified communication history](https://github.com/peecos/pios/blob/main/docs/unified-communication-history-v0.1.md) [Team package](https://github.com/peecos/pios/blob/main/docs/team-package-v0.1.md) [Workflow definition](https://github.com/peecos/pios/blob/main/docs/workflow-definition-v0.1.md) [Passing on a package](https://github.com/peecos/pios/blob/main/docs/passing-on-a-package-v0.1.md) [Entourage in a Box](https://github.com/peecos/pios/blob/main/docs/entourage-in-a-box-v0.1.md)
- **2026-12-16 · Learning: Pals: binding an execution to a Pal** A label, tab or folder never makes a session the Pal. An execution is bound explicitly to one exact definition revision, identifies itself when it opens, and treats the Pal's other threads as its own work. Includes a reference environment. *Applies to: Anyone giving agents lasting identities.* [PAL](https://github.com/peecos/pios/blob/main/docs/pal-v0.1.md) [Agent thread](https://github.com/peecos/pios/blob/main/docs/agent-thread-v0.1.md)
- **2026-12-12 · Update: PAL: portable Pal definitions** A Pal is a lasting, first-name collaborator identity that outlasts its model, session and machine. Published with a readable portable definition and lossless compatibility for earlier identities. *Applies to: Anyone working with named agents over time.* [PAL](https://github.com/peecos/pios/blob/main/docs/pal-v0.1.md)
- **2026-12-08 · Update: Persistent agent identity and profile model; Entourage in a Box named** Agents as persistent positions whose identity, commitments and history survive changes of technology. The combined personal product is named Entourage in a Box. A dedicated product site is added. [Entourage in a Box](https://github.com/peecos/pios/blob/main/docs/entourage-in-a-box-v0.1.md)
## November 2026

- **2026-11-06 · Update: PIOS 2.0 information lifecycle and device profiles** The master is enriched with the lifecycle of information from capture to retirement and with device profiles. [Master](https://peecos.github.io/pios/)
- **2026-11-05 · Learning: Operating document authority and recovery** Which document governs when several describe the same thing, and how to recover when working documents and the record disagree. *Applies to: Anyone whose agents work from documents.*
## October 2026

- **2026-10-09 · Update: Core app and mobile contract alignment** The reviewed contract between Core, apps and mobile: what a device may keep, what stays with Core, and how they reconcile. *Applies to: App builders on personal information.* [Mobile contract alignment](https://github.com/peecos/pios/blob/main/docs/pios-mobile-contract-alignment-2026-10-08.md)
## September 2026

- **2026-09-17 · Update: Capability library: review completed** The capability library closed its first review: capabilities for memory, knowledge integrity, governance of operations, devices, conversation continuity, collaboration, identity, people, review, exposure and direction, each as a technology-agnostic requirements document. *Applies to: Anyone specifying what a personal information system must be able to do.*
- **2026-09-15 · Update: Capability library: first publication** A library of capability requirements documents begins: notes, profile, knowledge, glossary, context, planning, workflow, events and history, governed actions.
- **2026-09-11 · Update: System boundaries and Solo packaging** What belongs inside a personal Core, what runs beside it, and how a single-owner package is put together. *Applies to: Self-hosters.*
- **2026-09-07 · Update: Hosting, Core boundaries, interoperability and portability** Where a Core can be hosted, what any host must leave to the owner, and how information moves between systems. *Applies to: Hosts and integrators.*
## July 2026

- **2026-07-24 · Update: Extension companion specifications; Core bundle portability** Companion specifications for extending PIOS, and clearer terms for moving a Core as a bundle.
- **2026-07-22 · Update: Plain-language openness guide** What is open, what the licences and trademarks mean, and how to take part, in plain words. *Applies to: Anyone deciding whether to build on PIOS.* [Openness](https://github.com/peecos/pios/blob/main/OPENNESS.md)
- **2026-07-16 · Learning: Governed Core shadow run** Evidence from running a governed Core alongside real use before relying on it. *Applies to: Anyone taking a personal Core into production.*
- **2026-07-12 · Update: Core distribution compatibility** What a distribution must keep to remain compatible, and the path for a hosted service to fork. *Applies to: Distributors and hosts.*
- **2026-07-09 · Update: PIOS 2.0 master published** The master documentation of the Personal Information Operating System is published in the peecos identity. [Master](https://peecos.github.io/pios/)
