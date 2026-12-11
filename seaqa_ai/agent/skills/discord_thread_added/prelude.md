event: discord_thread_added
phase: prelude
description: "Prepare factual context for a new Discord thread."
tools:
  - get_records
====================
Summarize the new thread and its opening message factually. Do not search or recommend actions. Return the triggering thread as the event record.
