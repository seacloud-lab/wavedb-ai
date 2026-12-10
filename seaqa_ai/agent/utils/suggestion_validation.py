"""Validation shared by suggestion creation and draft editing."""

import json
from copy import deepcopy


ISSUE_TYPES = ('Bug', 'Feature', 'Question')
TEXT_CONTENT_MODE = 'text'


def suggestion_tool_class(tool_name):
    from seaqa_ai.agent.utils import get_tools_map

    tool_class = get_tools_map().get(tool_name)
    if tool_class is None or not hasattr(tool_class, 'editable_content_mode'):
        return None
    return tool_class


def persisted_tool_names(allowed_tools):
    from seaqa_ai.agent.utils import get_tools_map

    tools_map = get_tools_map()
    names = set()
    for tool_name in allowed_tools or []:
        if tool_name in ('modify_suggestion', 'remove_suggestion'):
            continue
        tool_class = tools_map.get(tool_name)
        names.add(getattr(tool_class, 'persisted_tool_name', None) or tool_name)
    return names


def validate_labels(labels, available):
    if not isinstance(labels, list) or not labels or not all(isinstance(label, str) for label in labels):
        raise ValueError('suggested_labels must be a non-empty array of label names')
    stripped = [label.strip() for label in labels]
    if not all(stripped):
        raise ValueError('suggested_labels must be a non-empty array of label names')
    if not isinstance(available, list) or not available:
        raise ValueError('available_labels must be available to suggest labels')
    available_normalized = {str(label).casefold() for label in available}
    if any(label.casefold() not in available_normalized for label in stripped):
        raise ValueError('suggested_labels must be selected from available_labels')
    return stripped


def validate_issue_type(value):
    if value not in ISSUE_TYPES:
        raise ValueError('suggested_type must be Bug, Feature, or Question')


def validate_suggestion_content(tool_name, content):
    if not isinstance(content, str) or not content.strip():
        raise ValueError('suggestion_content must not be empty')
def _validate_payload_values(payload, context):
    """Validate and normalize supported payload field values in place."""
    if 'suggested_labels' in payload:
        payload['suggested_labels'] = validate_labels(
            payload['suggested_labels'],
            (context.get('trigger_record') or {}).get('available_labels'),
        )
    if 'suggested_type' in payload:
        validate_issue_type(payload['suggested_type'])
    if 'current_issue_type' in payload and not isinstance(payload['current_issue_type'], str):
        raise ValueError('current_issue_type must be a string')


def validate_client_draft(draft, context, *, original=None):
    """Validate a complete draft carried in from an earlier regeneration turn.

    - When ``original`` is None, ``draft`` is a ``draft:<uuid>`` added in an earlier turn.
    - When ``original`` is present, ``draft`` is a modified ``action:<pk>`` row and only
      fields that differ from the DB baseline are revalidated against live context.
    """
    tool_name = draft['tool_name']
    tool_class = suggestion_tool_class(tool_name)
    content_mode = getattr(tool_class, 'editable_content_mode', None)
    editable_fields = set(getattr(tool_class, 'editable_payload_fields', ()) or ())
    readonly_fields = set(getattr(tool_class, 'readonly_payload_fields', ()) or ())

    if original is None:
        if not draft['suggestion_reason'].strip():
            raise ValueError('suggestion_reason must not be empty')
        if content_mode is not None:
            validate_suggestion_content(tool_name, draft['suggestion_content'])
        elif draft['suggestion_content']:
            raise ValueError('This suggestion does not have editable content')
        payload = draft['suggestion_payload']
        if set(payload) - (editable_fields | readonly_fields):
            raise ValueError('This suggestion does not allow those payload fields to be modified')
        if editable_fields - set(payload):
            raise ValueError('Suggestion is missing required payload fields')
        _validate_payload_values(payload, context)
        return

    if draft['suggestion_reason'] != original['suggestion_reason'] and not draft['suggestion_reason'].strip():
        raise ValueError('suggestion_reason must not be empty')

    if draft['suggestion_content'] != original['suggestion_content']:
        if content_mode is None:
            raise ValueError('This suggestion does not have editable content')
        validate_suggestion_content(tool_name, draft['suggestion_content'])

    before, after = original['suggestion_payload'], draft['suggestion_payload']
    if set(before) - set(after):
        raise ValueError('Existing payload fields cannot be removed')
    changed_payload = {
        key: value for key, value in after.items()
        if key not in before or value != before[key]
    }
    if set(changed_payload) - editable_fields:
        raise ValueError('This suggestion does not allow those payload fields to be modified')
    if changed_payload:
        _validate_payload_values(changed_payload, context)
        after.update(changed_payload)


def apply_suggestion_changes(draft, changes, context):
    """Validate a ``modify_suggestion`` patch and return an updated copy."""
    if not isinstance(changes, dict) or not changes:
        raise ValueError('changes must be a non-empty object')
    tool_name = draft['tool_name']
    tool_class = suggestion_tool_class(tool_name)
    content_mode = getattr(tool_class, 'editable_content_mode', None)
    allowed = {'suggestion_reason', 'suggestion_payload'}
    if content_mode == TEXT_CONTENT_MODE:
        allowed.add('suggestion_content')
    if set(changes) - allowed:
        raise ValueError('Only content, reason, and supported payload fields may be modified')

    candidate = deepcopy(draft)
    if 'suggestion_reason' in changes:
        reason = changes['suggestion_reason']
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError('suggestion_reason must not be empty')
        candidate['suggestion_reason'] = reason
    if 'suggestion_content' in changes:
        validate_suggestion_content(tool_name, changes['suggestion_content'])
        candidate['suggestion_content'] = changes['suggestion_content']
    if 'suggestion_payload' in changes:
        payload_changes = changes['suggestion_payload']
        if not isinstance(payload_changes, dict) or not payload_changes:
            raise ValueError('suggestion_payload must be a non-empty object')
        editable_fields = set(getattr(tool_class, 'editable_payload_fields', ()) or ())
        if set(payload_changes) - editable_fields:
            raise ValueError('This suggestion does not allow those payload fields to be modified')
        patched_payload = deepcopy(payload_changes)
        _validate_payload_values(patched_payload, context)
        candidate['suggestion_payload'].update(patched_payload)
    return candidate
