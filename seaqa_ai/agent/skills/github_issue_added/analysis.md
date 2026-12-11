event: github_issue_added
phase: analysis
description: "Classify and research a new GitHub issue."
tools:
  - issues_search
  - documents_search
  - get_records
additional_output:
  recommended_actions:
    items:
      enum: [suggest_modify_type, suggest_assign_labels, suggest_reply, no_op]
  original_issue_type:
    type: string
    description: Exact issue type supplied by the source.
  classified_issue_type:
    type: string
    enum: [Bug, Feature, Question]
    description: Issue type classified from the title and body.
  suggested_labels:
    type: array
    items:
      type: string
    description: Exact available labels to suggest, or an empty array.
====================
Classify the issue as Bug, Feature, or Question. Search connector issues or documents only when evidence can affect the answer or a possible reply. Recommend `suggest_modify_type` and `suggest_assign_labels` independently when appropriate, and `suggest_reply` only when a supported external response is useful. Otherwise use exclusive `no_op`. Never create or link internal work items. Cite only returned reference labels and preserve uncertainty.
