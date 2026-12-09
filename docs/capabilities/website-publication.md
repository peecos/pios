# Capability Library website publication plan

**Status:** publication workflow; the capability route and projection tooling
are implemented. Verify the represented revision and live deployment for each
release rather than treating source synchronization as website publication.

## Delivered publication and current checkpoint

The initial library contribution and website projection merged September 17,
2026, followed by the reviewed reading-layout improvement. Exact merge revisions
and PRs are recorded in [work status](work-status.md#publication-state).

Public surfaces are the [capability inventory](https://www.peecos.org/pios/capabilities/),
[individual CRD pages](https://www.peecos.org/pios/capabilities/evaluate-outward-access-request/)
and [agent-readable index](https://www.peecos.org/pios-capabilities.txt).
On December 9, 2026, the live agent index and representative CRD identify source
revision `ac00ace2153c051a63ef6b1ca00f421df32c6aa4`. The matching checked-in website
projection contains 117 CRDs and 31 supporting documents. The representative
detail returns HTTP 200 and includes the readable document layout and explicit
“Known public realizations” label.

These observations verify the stated source pin and representative content;
they do not claim a new all-page rendering audit. The December handoff correction
postdates this projection and needs the normal sync/deployment before it is
represented by the website. Existing CRD publication is complete.

## Verified site mechanism

The initial inspection at `peecos/peecos-web` revision `08fd000` established
the following master-page mechanism, retained by the current sync tooling:

1. stores the rendered document in `src/content/pios-master.html`;
2. imports it as raw content from `src/pages/PiosMaster.tsx`;
3. registers `/pios/master` in `src/App.tsx`.

The website source therefore requires its own reviewed contribution. A commit to `peecos/pios` does not update the live site.

## Capability-library projection

- Route: `/pios/capabilities`.
- Index source of truth: `docs/capabilities/capability-inventory.md` in `peecos/pios`.
- Detail source of truth: each CRD under `docs/capabilities/crds/`.
- Website output: a human-facing inventory plus one HTML detail view per capability and public supporting document.
- Rendering rule: the website is a projection; it must not introduce requirements absent from the canonical Markdown.
- Privacy rule: restricted realization evidence is represented only by the public-safe status already present in the canonical source.

## Publication sequence

1. Obtain review clearance for the initial PIOS capability-library milestone. Completed, including narrow projection confirmation at PIOS commit `8fe83c6693b5fe4f38e10403fd9d48f84a497294`.
2. Synchronize the website branch with current `origin/main` without including unrelated local changes.
3. Run the existing `scripts/sync-pios-master.mjs` and `scripts/sync-pios-capabilities.mjs` against the committed PIOS source; do not rebuild an already implemented route.
4. Run lint, tests, build, internal-link checks, and a local rendering check.
5. Submit a separate website review contribution identifying the exact PIOS source revision represented.
6. Merge and deploy through the existing website workflow.
7. Verify the actual public URL, rendered capability count, detail links, and represented source revision.

## Publication report requirements

Report separately:

- PIOS source commit and review/merge state;
- website commit and review/merge state;
- actual route and live URL;
- represented PIOS revision;
- content, link, and rendering verification;
- any review, authentication, synchronization, or deployment blocker.
