event: github_issue_added
phase: prelude
description: "Prepare factual context for a new GitHub issue."
tools:
  - get_records
====================
Prepare a concise factual summary of the newly created GitHub issue. Use the triggering issue as the sole event record, preserve the supplied type, labels, and state, and do not search or recommend actions. Return the issue identity first in `event_related_records`.
