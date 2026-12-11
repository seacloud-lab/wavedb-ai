"""Shared schemas and validation for record identities."""

from seaqa_ai.utils import gen_record_hash
from seaqa_ai.utils.constants import ConnectionType


CONNECTION_RECORD_SOURCE_TYPES = ConnectionType.get_document_connection_types() + ConnectionType.get_issue_connection_types() + ConnectionType.get_task_connection_types()

ALL_SOURCES_TYPES = CONNECTION_RECORD_SOURCE_TYPES


def record_identity_schema(*, nested=False):
    properties = {
        'source_type': {
            'type': 'string',
            'enum': list(ALL_SOURCES_TYPES),
            'description': 'The record source type.',
        },
        'connection_id': {
            'type': 'integer',
            'description': 'The connection ID for this record.',
        },
        'record_id': {
            'type': 'integer',
            'description': 'The SeaDB primary key of the record.',
        },
    }
    schema = {
        'type': 'object',
        'properties': properties,
        'required': ['source_type', 'connection_id', 'record_id'],
        'additionalProperties': False,
    }
    return schema


def identity_key(identity):
    """Return the (source_type, connection_id, record_id) key of an identity dict, or None."""
    if not isinstance(identity, dict):
        return None
    source_type = identity.get('source_type')
    connection_id = identity.get('connection_id')
    record_id = identity.get('record_id')
    if (
        not isinstance(source_type, str)
        or not source_type
        or isinstance(connection_id, bool)
        or not isinstance(connection_id, int)
        or not isinstance(record_id, int)
    ):
        return None
    return source_type, connection_id, record_id


def record_key(source_type, connection_id, record_id) -> str:
    """Build the canonical hash key for a record identity."""
    return gen_record_hash(source_type, connection_id, record_id)


def validate_record_identity(source_type, connection_id, record_id):
    source_type = str(source_type or '').strip()
    if source_type not in ALL_SOURCES_TYPES:
        available_source_types = ', '.join(ALL_SOURCES_TYPES)
        raise ValueError(
            f'Unsupported record source type: {source_type}. '
            f'Available source types: {available_source_types}'
        )
    if isinstance(record_id, bool) or not isinstance(record_id, int):
        raise ValueError('record_id must be an integer')
    if isinstance(connection_id, bool) or not isinstance(connection_id, int):
        raise ValueError(f'connection_id must be an integer for {source_type}')
    return source_type
