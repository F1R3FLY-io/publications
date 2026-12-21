---
doc_type: todos
version: "1.0"
last_updated: "2026-12-21"
mr_status:
  ready: false
  target_branch: dev
---

# Publication review tasks

Use the [accounting index](../cost-accounting/README.md) for the source documents.

Resolve feedback with the authors in the publication review. Link each task to the discussion and the reviewed paper revision.

## EPIC-001 — Accounting reference review

```yaml
epic_id: EPIC-001
title: "Accounting reference review"
status: pending
priority: p2
created_at: "2026-12-21"
claimed_by: null
claimed_at: null
tasks:
  - id: TASK-001-1
    title: "Check the design references"
    status: pending
    acceptance:
      - "D24 and D25 each identify the funding condition and payment result."
      - "The review records the paper revision and the corresponding node reference."
  - id: TASK-001-2
    title: "Record the disposition of publication feedback"
    status: pending
    acceptance:
      - "Each comment identifies the applicable paper and the decision owner."
      - "The review distinguishes publication edits from implementation or protocol work."
      - "Any accepted source change identifies its corresponding PDF revision."
```

Track protocol adoption in the implementing project.
