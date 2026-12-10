event: email_message_received
phase: handling
description: "Create an Analysis-selected email reply."
tools:
  - suggest_reply
====================
Create a pending reply only when Analysis selected `suggest_reply`. Use the supplied `reply_to` only when non-empty, and keep personal contacts and sensitive content out of the reply unless required. Do not search or retrieve records. Report actual outcomes; do not claim delivery.
