# PAL legacy identity compatibility v0.1

Status: optional reference contract and offline reference adapter. No runtime
migration, new identity, adoption or authority is established by this format.

An adopted persistent identity such as `agent_40000000-0000-4000-8000-000000000001`
must survive PAL terminology changes verbatim. Renaming its field to `pal_id`
does not make it valid under the ordinary qualified-ID schema. Prefixing it,
issuing a UUID, or removing operational fields to force validation loses the
claimed compatibility. A technical agent ID is not automatically an adopted Pal.

## Select the applicable representation

| Existing identity | Representation | Reference in a new PAL thread |
|---|---|---|
| Already namespace-qualified persistent identity | Ordinary `pal-profile-v0.1` definition; preserve its literal ID and retain original operational records | Same qualified string |
| Adopted unqualified persistent identity | Versioned `pal.legacy-identity-view` retaining its entire selected source record | Explicit `{source_namespace_ref, pal_id}` object |
| Only a native session, runtime, member, or blueprint ID | Keep the native record/blueprint; it is not an adopted Pal | No automatic Pal identity mapping |

Ordinary `pal_id` and string references retain their qualified-ID semantics.
The compatibility view is a separate format, not a global exception allowing
arbitrary unqualified strings in ordinary profiles or references. Select the
original identity based on its authority and adoption evidence, not its spelling.

## Lossless source and derived view

```json
{
  "record_type": "pal.legacy-identity-view",
  "schema_version": "0.1",
  "source_namespace_ref": "example:legacy-identity-authority",
  "source_record_ref": "example:legacy-profile@7",
  "source_record": {
    "agent_id": "agent_40000000-0000-4000-8000-000000000001",
    "presentation": {"display_name": "Personal Assistant"},
    "accountability": {"assignment_id": "assignment-existing-17"},
    "native_bindings": {"conversation_id": "conversation-existing-9"}
  },
  "field_map": {
    "pal_id": "/agent_id",
    "pal_name": "/presentation/display_name"
  },
  "pal": {
    "pal_id": "agent_40000000-0000-4000-8000-000000000001",
    "pal_name": "Personal Assistant"
  },
  "pal_ref": {
    "source_namespace_ref": "example:legacy-identity-authority",
    "pal_id": "agent_40000000-0000-4000-8000-000000000001"
  }
}
```

This small synthetic source illustrates a deployment-specific shape; it does
not claim to satisfy the earlier PIOS profile schema. The
[complete fixture](examples/pal-legacy-identity-view-v0.1.json) retains a
populated source that does satisfy that earlier schema, with a literal legacy
ID, original assignment references, execution bindings and unknown extension
metadata. All names, references and IDs in these examples are fictional.

`source_record` is the **complete selected source JSON**, unchanged, not a
filtered list of fields the adapter understands. Original names, values,
revisions, ownership/classification, grants, history, pending operations,
assignment IDs and native bindings stay where the source placed them.
`source_schema_ref` can identify its existing contract. An envelope does not
silently revalidate, upgrade or reinterpret that source under a different one.
JSON data preservation does not promise original whitespace, key order or
serialized bytes; retain the original artifact when byte identity matters.

`field_map` explicitly selects two non-root JSON Pointers relative to
`source_record`. The adapter must resolve both to strings and compare them
exactly with the projection; it must not guess, trim, stringify or coerce.
Sources with another shape supply their actual pointers. Missing/unmappable
values are errors; retain the source and report the mapping unsupported.
This v0.1 view intentionally projects only identity and name. Richer source
information remains available through the retained source and its references.

The `pal` member is a derived display view, **not** an ordinary standalone
PAL profile. Do not export that member alone and claim schema conformance.
A `PAL.md` view may link this declared compatibility record and source; it
must label the representation instead of implying ordinary profile validation.
Neither file is automatically loaded by any agent framework.

## Resolving identity across environments

Resolve `pal_ref` by the exact pair `(source_namespace_ref, pal_id)`.
`source_namespace_ref` names the **original stable identity authority**, not
a current machine, app instance, employer, operator or source file location.
It disambiguates the same legacy literal issued by two different authorities;
it is not prepended to, or substituted for, the adopted ID. Preserve this pair
when the Pal moves. A new affiliation or source location does not reissue it.
Use existing governed identity resolution/continuity records if an authority
must be relocated or linked; this format creates no new registry or aliases.

A new PAL thread keeps its existing qualified `thread_id`, its name (often
General), and this explicit object as `pal_ref`. Ordinary threads still use
the qualified identity string. The [PAL thread schema](schemas/pal-thread-v0.1.schema.json)
references the versioned compatibility schema's `identity_reference` definition.
Validators must register that schema locally; the reference helper does so
without network retrieval. A consumer that accepts only strings must declare
the object unsupported, not stringify it or mint an alias behind the scenes.
This typed reference can also be selected by an integration's assignment/work
contract; it does not silently change the native contract of existing records.

Existing native conversation, tab, email and session IDs remain in their
source namespaces. They do not become universal `thread_id` values by field
renaming. This adapter does not create a thread, bind a session or restore one.

## Accountability, source authority and updates

The retained embedded `accountability` is the same scoped legacy assignment,
with the same ID, mandate and execution bindings. Additional concurrent
assignments use the integration's separate authoritative records, each with
its own scope and ID and an explicit Pal relationship. Never overwrite the
first assignment or collapse several into a legacy singleton. A legacy writer
may operate only on its supported scope; unsupported combined writes fail.

This is a **generated, read-only snapshot**, not a second editable master.
`source_record_ref` identifies the selected source, preferably a revision;
source revision/provenance remain intact. Update the existing source through
its own authority/revision contract, then regenerate. The reference adapter
has no writeback function. Equality checks detect a mismatched projection, not
a forged, incomplete or stale input: the integration must verify the snapshot
against its authoritative source. Moving a file grants no current authority.

A full view can contain confidential source metadata. Govern it under the
source's existing rights; format portability is not permission to export it.
If disclosure requires filtering, retain the full original at its authorized
source and label the permitted representation as partial under a separate
contract. Do not claim that filtered content is this lossless source view.
Credentials, runtime activation and source access keep their own boundaries.

## Reference validation

[Schema](schemas/pal-legacy-identity-view-v0.1.schema.json) validation checks
shapes and versions. [The offline adapter](../scripts/pal_legacy_view.py)
additionally checks exact mapped source values and scoped-reference equality.
Both are required to claim this compatibility contract. The adapter accepts
Python JSON data and returns copies; callers retain their existing storage,
grants, source verification and publication controls.

```python
from scripts.pal_legacy_view import build_view, restore_source, validate_view

view = build_view(
    original_record,
    source_namespace_ref="example:legacy-identity-authority",
    source_record_ref="example:legacy-profile@7",
    id_pointer="/agent_id",
    name_pointer="/presentation/display_name",
)
validate_view(view)
assert restore_source(view) == original_record
```

Run `python3 -B -m unittest discover -s tests -p 'test_pal*.py' -v` with
`jsonschema>=4.18,<5` and date-time format support installed. Checks cover round-trip
preservation, unknown metadata, assignment/native bindings, scoped identity
collisions, thread references, malformed mappings and unchanged ordinary IDs.
This is reference-format evidence, not a deployed or authenticated adapter.
