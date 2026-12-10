event: email_message_received
phase: prelude
description: "Prepare factual context for a new email message."
tools:
  - get_records
====================
Summarize the received message and its thread context factually. Keep the triggering message primary, note only verified stale/current context, and avoid exposing unnecessary personal or sensitive content. Do not recommend actions in Prelude.
