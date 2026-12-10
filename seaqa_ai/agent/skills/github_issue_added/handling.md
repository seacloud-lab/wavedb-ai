event: github_issue_added
phase: handling
description: "Create Analysis-selected GitHub issue suggestions."
tools:
  - suggest_modify_type
  - suggest_assign_labels
  - suggest_reply
====================
Execute only Analysis-selected actions. For type changes, use the exact supplied and classified types. For labels, use only Analysis-provided labels present in `available_labels`. For replies, use only selected evidence and URLs. Do not search, retrieve, create internal work items, or add actions. Report actual outcomes without claiming publication.
