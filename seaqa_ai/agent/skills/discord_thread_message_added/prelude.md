event: discord_thread_message_added
phase: prelude
description: "Prepare factual context for a new Discord message."
tools:
  - get_records
====================
Summarize the new message and its thread context factually. Keep the triggering message primary, note only verified stale/current context, and do not recommend actions.
