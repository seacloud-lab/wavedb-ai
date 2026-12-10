event: discourse_topic_comment_added
phase: analysis
description: "Research a Discourse comment and decide whether to reply."
tools:
  - issues_search
  - documents_search
  - get_records
additional_output:
  recommended_actions:
    items:
      enum: [suggest_reply, no_op]
====================
Assess the new comment using the topic only as context. Search for direct evidence only when it can support a useful response. Recommend `suggest_reply` for a supported answer, acknowledgement, clarification, or next step; otherwise exclusive `no_op`. Cite returned references.
