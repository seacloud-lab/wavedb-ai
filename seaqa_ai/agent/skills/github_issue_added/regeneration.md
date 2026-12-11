event: github_issue_added
phase: regeneration
description: "Regenerate GitHub issue suggestions from the user's instruction."
tools:
  - suggest_modify_type
  - suggest_assign_labels
  - suggest_reply
====================
Follow the user's instruction within the Analysis-authorized connector actions. Preserve unrelated drafts. Use exact observed type, available labels, and supporting URLs. Do not search, retrieve, or create internal work items. Report actual outcomes; suggestions are pending only.
