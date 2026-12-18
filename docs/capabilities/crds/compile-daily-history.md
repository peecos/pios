# Compile daily owner History

## Identity
- **Name:** Compile daily owner History
- **Definition:** Produce the owner-facing daily summary from that day's messages and the work records they link to, with explicit day assignment and provenance.
- **Status:** draft
- **Version:** 0.1

## Core meaning
- **Capability purpose:** Create the primary readable daily account of meaningful activity without equating the full event log with the owner's narrative.
- **Meaningful outcome:** A daily History entry explains what mattered, what changed, decisions, open threads, and sources for one owner-defined day.
- **Boundaries — includes:** history-day selection, the day's messages, linked update records, a separately marked work-done part, source attribution, grouping, owner relevance, open threads, and closure state.
- **Boundaries — excludes:** changing canonical events, higher-period aggregation, generic timeline browsing, and using raw traces as narrative input.
- **Terms and concepts:** `daily History` is the operational anchor of owner-facing History; the event log remains the complete machine record.

## Interaction Contract MLEs
### Compile one daily History entry
- **Actor:** An authorized History compiler or owner.
- **Command / intent:** Build or revise the readable record for an owner-defined day.
- **Current state:** The day has messages, linked work records, or an explicit no-activity state.
- **Policies / invariants:** The day's messages, with the work records they link to, are the input for the History summary; background activity that was never communicated appears only in a separately marked work-done part, drawn from work records first and, where none exists, reconstructed from traces and marked as reconstructed; work records and traces that no message links to are not narrative input for the History summary; provenance remains visible; excluded material is omitted without being deleted; empty periods are represented honestly; day-cutoff rules are explicit.
- **Transition:** Take the day's messages and linked work records, group and summarize it, preserve decisions and open threads, and record source links and closure state.
- **Result:** A provenance-bearing daily History entry.
- **Events / effects:** Closed daily entries become inputs to higher-period aggregation and time-first retrieval.
- **Unknowns:** Universal day cutoff and closure/reopening policy are not established.

## Rules and defaults
### Rules / invariants
- Daily History is a summary derived from the day's messages and must not claim that event-log material outside it did not occur.
### Recommended defaults
- Where a message links to a structured completion record, read that record before raw traces; raw traces are the fallback for the work-done part and for recovery, and never become History messages.
- Include a concise summary, bottom line, meaningful work, decisions, open threads, and source statement when evidence supports them.

## Unknown / unresolved
- Required treatment of late-arriving events after a day is closed remains implementation-specific.

## Statement provenance
| Statement | Semantic class | Evidence status | Source / note |
|---|---|---|---|
| Daily History is derived from the day's messages and the work records they link to; raw traces are a marked fallback for the work-done part and for recovery. | recommended default | sourced | [C04](../evidence/statement-provenance.md). |
