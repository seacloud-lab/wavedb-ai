event: email_message_received
phase: analysis
description: "Research a received email and recommend a reply."
tools:
  - issues_search
  - documents_search
  - get_records
additional_output:
  recommended_actions:
    items:
      enum: [suggest_reply, no_op]
  reply_to:
    type: array
    items:
      type: string
    description: Observed original requester addresses for a forwarded request, otherwise an empty array.
====================
Triage the new email as a support request, notification, or spam. For notifications or spam use exclusive `no_op`. For support requests, search only when it can support a useful reply. Recommend `suggest_reply` for direct evidence, an acknowledgement, clarification, or a supported next step; otherwise `no_op`. Set `reply_to` only to addresses observed in a forwarded request. Protect sensitive email content.
