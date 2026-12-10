event: discourse_topic_added
phase: analysis
description: "Research a new Discourse topic and decide whether to reply."
tools:
  - issues_search
  - documents_search
  - get_records
additional_output:
  recommended_actions:
    items:
      enum: [suggest_reply, no_op]
====================
Assess the topic for a supported external response. Search connector issues or documents only when evidence can support a direct answer or useful next step. Recommend `suggest_reply` when justified; otherwise exclusive `no_op`. Cite only returned reference labels.
