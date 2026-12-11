event: email_thread_added
phase: handling
description: "Create an Analysis-selected email reply."
tools:
  - suggest_reply
====================
Create a pending reply only when Analysis selected `suggest_reply`; otherwise make no call. Use only selected evidence and observed recipients. Do not search, retrieve, or alter mailbox state. Report actual outcomes without claiming delivery.
