event: discord_thread_added
phase: analysis
description: "Research a new Discord thread and decide whether to reply."
tools:
  - issues_search
  - documents_search
  - get_records
additional_output:
  recommended_actions:
    items:
      enum: [suggest_reply, no_op]
====================
Assess the opening message for a supported response. Search only when results can provide direct evidence or a useful next step. Recommend `suggest_reply` when justified; otherwise exclusive `no_op`. Cite returned references.
