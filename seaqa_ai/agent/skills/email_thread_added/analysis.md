event: email_thread_added
phase: analysis
description: "Triage a new email thread and recommend a reply."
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
Triage the email as spam, notification, or support content. Use `no_op` for spam and notifications. For support, search only when it can support a useful reply and recommend `suggest_reply` for a supported answer, acknowledgement, clarification, or next step. Set `reply_to` only to observed original requester addresses in a forwarded message. Protect sensitive data.
