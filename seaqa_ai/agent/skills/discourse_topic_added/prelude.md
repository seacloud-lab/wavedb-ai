event: discourse_topic_added
phase: prelude
description: "Prepare factual context for a new Discourse topic."
tools:
  - get_records
====================
Summarize the newly created topic, its body, and material current context factually. Do not search or recommend actions. Return the triggering topic as the event record.
