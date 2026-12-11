event: github_issue_comment_added
phase: handling
description: "Create an Analysis-selected GitHub comment reply."
tools:
  - suggest_reply
====================
Create a pending reply only when Analysis selected `suggest_reply`. Address the current unresolved comment, use only selected supporting URLs, and do not search or retrieve records. Report the tool outcome; do not claim the reply was posted.
