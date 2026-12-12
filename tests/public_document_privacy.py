"""Heuristics for deployment-neutral public profiles, not a complete privacy audit.

Use naming shapes instead of real private identifiers in this public test code.
New shapes still require publication review; these checks are not an allowlist.
"""


PRIVATE_LOCATION_MARKERS = ("/Users/", "~/")
PRIVATE_DEPLOYMENT_PATTERNS = (
    r"\b[\w-]+-wiki/",                  # Named private vault paths.
    r"\b[\w-]+AI/",                    # Named local AI application-data paths.
    # Preserve generic schema fields/states; reject concrete owner IDs.
    r"\bowner_(?!id\b|ref\b|example\b|confirmed\b)[a-z0-9_-]+\b",
    r"\b[a-z0-9]+-agents?-vm\b",        # Named agent hosts.
    r"\b[A-Za-z0-9]+-Ally-Mac\b",       # Named Apple runner hosts.
)
PRIVATE_EVIDENCE_PATTERNS = (
    r"\b[a-f0-9]{16}\b",               # Short evidence IDs, not public Git SHAs.
    r"\b\d{1,3}(?:,\d{3})+\b",         # Instance-specific bulk counts.
    r"\b\d+-file\b",                   # Instance-specific file-count claims.
)


def assert_public_profile(test, text, *, exclude_measurements=False):
    for marker in PRIVATE_LOCATION_MARKERS:
        with test.subTest(private_location=marker):
            test.assertNotIn(marker, text)
    patterns = PRIVATE_DEPLOYMENT_PATTERNS
    if exclude_measurements:
        patterns += PRIVATE_EVIDENCE_PATTERNS
    for pattern in patterns:
        with test.subTest(private_pattern=pattern):
            test.assertNotRegex(text, pattern)
