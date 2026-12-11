event: github_issue_comment_added
phase: analysis
description: "Research a GitHub issue comment and decide whether to reply."
tools:
  - issues_search
  - documents_search
  - get_records
additional_output:
  recommended_actions:
    items:
      enum: [suggest_reply, no_op]
====================
Assess the new comment, using the parent issue only as context. Search for direct evidence only if it can support a useful reply. Recommend `suggest_reply` for a supported answer, acknowledgement, clarification, or next step; otherwise choose exclusive `no_op`. Cite returned references and do not infer resolution from weak matches.
