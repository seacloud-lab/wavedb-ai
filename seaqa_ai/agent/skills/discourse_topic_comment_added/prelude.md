event: discourse_topic_comment_added
phase: prelude
description: "Prepare factual context for a new Discourse comment."
tools:
  - get_records
====================
Summarize the new comment and parent topic factually. Keep the triggering comment primary, note only verified stale/current context, and do not recommend actions.
