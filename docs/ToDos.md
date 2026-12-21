---
doc_type: todos
version: "1.0"
last_updated: "2026-12-21"
mr_status:
  ready: false
  target_branch: dev
---

# Tasks and Epics

Use the [accounting index](../cost-accounting/README.md) for the source documents.

Track [user stories](UserStories.md), [user flows](User-Flows.md), [deferred work](Backlog.md) and [completed work](CompletedTasks.md) separately.

## Active Epics

### EPIC-001 — Accounting reference review

```yaml
epic_id: EPIC-001
title: "Accounting reference review"
status: pending
priority: p2
user_story: US-001
user_flow: FLOW-001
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

## Task states

Use `pending` for unclaimed work. Set `in_progress` when an owner records a claim and time.
For `blocked` work, identify the dependency. Record review evidence before marking a task `complete`.
Move a completed epic to the completion record with its review link and accepted revision.
