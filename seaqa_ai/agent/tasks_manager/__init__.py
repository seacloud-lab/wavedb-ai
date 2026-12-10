import logging
from datetime import datetime, timezone
from uuid import uuid4

from seaqa_ai.agent.models import AgentTask

from .constants import (
    AGENT_TASK_QUEUE_NAME,
    AGENT_TASK_SCHEMA_VERSION,
)
from .serializer import AgentTaskSerializer

logger = logging.getLogger(__name__)


class TaskManager:
    """Persist agent tasks in Redis and debounce selected events in memory."""

    def __init__(self, redis_connection):
        self._redis_connection = redis_connection

    def submit(self, task: AgentTask) -> bool:
        return self._enqueue(task)

    def _enqueue(self, task: AgentTask) -> bool:
        try:
            self._redis_connection.lpush(AGENT_TASK_QUEUE_NAME, AgentTaskSerializer.serialize(task))
            logger.debug(
                'Queued agent task %s for project %s (trigger=%s:%s)',
                task.task_id,
                task.project_uuid,
                task.trigger_event.source_type,
                task.trigger_event.record_id,
            )
            return True
        except Exception:
            logger.exception('Failed to queue agent task %s', task.task_id)
            return False
