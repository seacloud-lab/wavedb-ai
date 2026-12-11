event: github_issue_comment_added
phase: prelude
description: "Prepare factual context for a new GitHub issue comment."
tools:
  - get_records
====================
Summarize the new comment and its parent issue factually. Keep the triggering comment primary, noting only verified stale/current context. Do not search, retrieve additional records, or recommend actions. Return the successfully loaded parent issue as the event record.
