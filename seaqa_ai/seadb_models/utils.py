from seaqa_ai.utils.constants import ConnectionType
from seaqa_ai.seadb_models.models import SchemaTables


SCHEMA_TABLE_CONNECTION = {
    ConnectionType.GITHUB_ISSUE.value: SchemaTables.GITHUB_ISSUES,
    ConnectionType.DISCOURSE_FORUM.value: SchemaTables.DISCOURSE_TOPICS,
    ConnectionType.SITE.value: SchemaTables.WEB_CRAWL,
    ConnectionType.SEAFILE.value: SchemaTables.SEAFILE,
    ConnectionType.EMAIL.value: SchemaTables.THREAD,
    ConnectionType.GENERAL_TASK.value: SchemaTables.GENERAL_TASK,
    ConnectionType.LINEAR.value: SchemaTables.LINEAR_ISSUES,
    ConnectionType.DISCORD.value: SchemaTables.DISCORD_THREADS,
    ConnectionType.JIRA_ISSUE.value: SchemaTables.JIRA_ISSUES,
}

def get_connection_table_name(connection_type, connection_id=None):
    """Resolve the primary table name for a connector type and ID."""
    connection_schema_table = SCHEMA_TABLE_CONNECTION.get(connection_type)
    if not connection_schema_table:
        return ''
    return connection_schema_table.table_name(connection_id)
